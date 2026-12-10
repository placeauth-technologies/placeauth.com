/* Browser smoke checks for published static routes and existing conversion paths. */
const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const {resolve}=require('node:path');
const assert=require('node:assert/strict');
const root=resolve(__dirname,'..');
const server=spawn('python3',['-m','http.server','8080','--bind','127.0.0.1','--directory',root],{stdio:'ignore'});
const origin='http://127.0.0.1:8080';
const routes=['/','/assessment/','/design-partners/','/integration/','/why-placeauth/','/investors/','/evidence/'];
(async()=>{
 let browser;
 try{
  for(let i=0;i<40;i++){try{if((await fetch(origin)).ok)break;}catch{}await new Promise(r=>setTimeout(r,100));}
  browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined});
  const page=await browser.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
  for(const width of [1440,768,390,320]){
   await page.setViewportSize({width,height:900});
   for(const route of routes){
    assert.equal((await page.goto(origin+route)).status(),200);
    assert.equal(await page.locator('h1').count(),1,route);
    assert.equal(await page.locator('main').count(),1,route);
    assert.equal(await page.locator('link[rel=canonical]').getAttribute('href'),'https://placeauth.com'+route);
    const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
    assert.equal(overflow,false,`${route} overflows at ${width}`);
    const ids=await page.locator('[id]').evaluateAll(nodes=>nodes.map(n=>n.id));
    assert.equal(ids.length,new Set(ids).size,`Duplicate IDs on ${route}`);
    if(width===390){await page.getByRole('button',{name:'Open menu',exact:true}).click();await page.locator('#mobile-navigation').getByRole('link',{name:'Investors',exact:true}).click();assert.equal(new URL(page.url()).pathname,'/investors/');}
   }
  }
  await page.goto(origin+'/');
  const links=await page.locator('a[href]').evaluateAll(nodes=>nodes.map(n=>n.href));
  for(const route of routes.slice(1)){await page.goto(origin+route);links.push(...await page.locator('a[href]').evaluateAll(nodes=>nodes.map(n=>n.href)));}
  for(const href of new Set(links)){
   if(href.startsWith('mailto:')){const u=new URL(href);assert.equal(u.pathname,'contact@placeauth.com');continue;}
   if(!href.startsWith(origin))continue;
   const u=new URL(href,origin);assert.equal((await fetch(u,{method:'HEAD'})).status,200,href);
   if(u.hash){await page.goto(u.href);assert.ok(await page.locator('[id]').evaluateAll((nodes,id)=>nodes.some(n=>n.id===id),u.hash.slice(1)),href);}
  }
  await page.goto(origin+'/');await page.setViewportSize({width:1440,height:1000});await page.screenshot({path:'/tmp/placeauth-desktop.png',fullPage:true});await page.screenshot({path:'/tmp/placeauth-hero.png'});
  await page.setViewportSize({width:390,height:844});await page.screenshot({path:'/tmp/placeauth-mobile.png',fullPage:true});
  assert.deepEqual(errors,[]);console.log('PASS: seven routes at four viewport widths; no overflow, script errors or duplicate IDs; mobile navigation, local links, anchors, canonicals and email inquiries.');
 }finally{if(browser)await browser.close();server.kill();}
})().catch(e=>{console.error(e);process.exitCode=1});
