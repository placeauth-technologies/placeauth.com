import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js';

// Animate the deployed light emblem without recoloring or redrawing it.
const host = document.querySelector('#spatial-core');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const fallback = () => host.classList.remove('is-animated');
try {
  if (!host || reducedMotion.matches) { if (host) fallback(); }
  else {
    const logoImage = host.querySelector('.live-spatial-static');
    const texture = await new THREE.TextureLoader().loadAsync(logoImage.currentSrc || logoImage.src);
    texture.colorSpace = THREE.SRGBColorSpace;
    if (reducedMotion.matches) {
      texture.dispose();
      throw new Error('Reduced motion is active.');
    }
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(30, 1, .1, 80);
    camera.position.set(0, 0, 9.7);
    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, powerPreference: 'low-power' });
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.6));
    renderer.setClearColor(0x000000, 0);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.3;
    renderer.domElement.setAttribute('aria-hidden', 'true');
    host.append(renderer.domElement);

    const core = new THREE.Group();
    scene.add(core);
    const emblem = new THREE.Mesh(
      new THREE.PlaneGeometry(4.8, 4.8),
      new THREE.MeshBasicMaterial({
        map: texture,
        transparent: true,
        alphaTest: 0.02,
        side: THREE.FrontSide,
        toneMapped: false
      })
    );
    // Center the visible artwork inside the asset's square transparent bounds.
    emblem.position.y = 0.36;
    core.add(emblem);
    const ringMaterial = new THREE.LineBasicMaterial({ color: 0x398cff, transparent: true, opacity: .5, depthWrite: false });
    const ringCyan = new THREE.LineBasicMaterial({ color: 0x25c8df, transparent: true, opacity: .4, depthWrite: false });
    // Translucent wire rings form a light spatial field around the emblem.
    const rings = new THREE.Group(); core.add(rings);
    function ellipse(rx,ry,rotation,material,z=0) {
      const points=[]; for(let i=0;i<=192;i++){const a=i/192*Math.PI*2;points.push(new THREE.Vector3(Math.cos(a)*rx,Math.sin(a)*ry,z));}
      const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints(points),material);line.rotation.set(...rotation);rings.add(line);return line;
    }
    ellipse(2.72,1.55,[.88,.05,-.22],ringMaterial,-.08);
    ellipse(2.67,1.42,[1.12,-.08,.35],ringCyan,-.42);
    ellipse(2.83,1.64,[.48,.04,.65],ringMaterial,-.66);
    // A single pulse travels a thin outer orbit; it decorates the field, not the logo.
    const pulseOrbit = new THREE.Group(); core.add(pulseOrbit);
    const pulseMesh = new THREE.Mesh(new THREE.SphereGeometry(.055,14,10), new THREE.MeshBasicMaterial({color:0x69ecdb}));
    pulseMesh.position.set(2.72,0,-.08); pulseOrbit.add(pulseMesh);
    const glow = new THREE.Mesh(new THREE.SphereGeometry(.12,12,8), new THREE.MeshBasicMaterial({color:0x32d9cc,transparent:true,opacity:.2})); glow.position.copy(pulseMesh.position); pulseOrbit.add(glow);

    const resize = () => {
      const w=Math.max(1,host.clientWidth), h=Math.max(1,host.clientHeight);
      renderer.setSize(w,h,false); camera.aspect=w/h; camera.updateProjectionMatrix();
      core.scale.setScalar(Math.min(.98, h / 550, w / 530));
    };
    const observer = new ResizeObserver(resize); observer.observe(host); resize();
    let pointerX=0,pointerY=0,targetX=0,targetY=0;
    host.addEventListener('pointermove',e=>{const r=host.getBoundingClientRect();targetY=((e.clientX-r.left)/r.width-.5)*.14;targetX=-((e.clientY-r.top)/r.height-.5)*.1;},{passive:true});
    host.addEventListener('pointerleave',()=>{targetX=targetY=0;},{passive:true});
    let frame=0, last=0, elapsed=0, stopped=false;
    const animate=(now)=>{
      if(stopped)return;
      const dt=Math.min(.05,(now-last)/1000||0);last=now;elapsed+=dt;
      // Cap active rendering to ~40fps and gently slow emblem motion for a premium cadence.
      if(now-frame>24){frame=now;emblem.rotation.y=Math.sin(elapsed*.48)*.26;emblem.rotation.x=Math.sin(elapsed*.24)*.035;pointerX+=(targetX-pointerX)*.035;pointerY+=(targetY-pointerY)*.035;core.rotation.y=pointerY;core.rotation.x=pointerX;core.position.y=Math.sin(elapsed*.5)*.035;rings.rotation.y=elapsed*.055;pulseOrbit.rotation.z=elapsed*.28;renderer.render(scene,camera); host.classList.add("is-animated");}
      requestAnimationFrame(animate);
    };
    if(document.hidden) stopped=true; else requestAnimationFrame(animate);
    document.addEventListener('visibilitychange',()=>{if(document.hidden){stopped=true;}else if(stopped && renderer.domElement.isConnected && !reducedMotion.matches){stopped=false;last=0;requestAnimationFrame(animate);}});
    reducedMotion.addEventListener('change',()=>{if(reducedMotion.matches){stopped=true;renderer.domElement.remove();fallback();observer.disconnect();}});
    renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();stopped=true;renderer.domElement.remove();fallback();observer.disconnect();},{once:true});
  }
} catch (error) { console.warn('Spatial Core fallback activated.', error); if(host) fallback(); }
