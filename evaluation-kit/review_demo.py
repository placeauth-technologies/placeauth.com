#!/usr/bin/env python3
"""Read-only synthetic public-demo review. No credentials, writes or equipment control."""
import argparse
from datetime import datetime,timezone
import json
from pathlib import Path
import ssl
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit

CASES={'receiving':'permit','loading':'conditional','staff':'deny','different-purpose':'deny','unlisted-action':'deny'}
MAX_BYTES=65536

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        raise ValueError('Redirect refused; use the exact documented demo origin')

def origin(value):
    u=urlsplit(value)
    if u.username or u.password or u.query or u.fragment or u.path not in ('','/'):
        raise argparse.ArgumentTypeError('Use an origin only; no credentials, query or path')
    if u.scheme not in ('http','https') or not u.hostname:
        raise argparse.ArgumentTypeError('Use an HTTP(S) origin')
    if u.hostname not in ('127.0.0.1','localhost','::1') and value.rstrip('/')!='https://demo.placeauth.com':
        raise argparse.ArgumentTypeError('This public kit accepts only the documented public demo or localhost')
    return value.rstrip('/')

def diagnostic(result):
    if not isinstance(result,dict) or result.get('simulation_only') is not True or result.get('action_authorized') is not False or result.get('admission_granted') is not False:
        raise ValueError('Response did not preserve the diagnostic no-grant boundary')
    if result.get('policy_outcome') not in ('permit','conditional','deny'):
        raise ValueError('Unsupported diagnostic outcome')
    if not isinstance(result.get('requirements'),list) or any(not isinstance(x,str) for x in result['requirements']):
        raise ValueError('Malformed requirements')
    if not isinstance(result.get('reason'),str) or not result['reason']:
        raise ValueError('Missing decision explanation')
    return result

def review(base):
    opener=urllib.request.build_opener(NoRedirect(),urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    observations=[]
    def get(path):
        started=time.perf_counter()
        for attempt in range(3):
            try:
                with opener.open(base+path,timeout=10) as response:
                    if response.geturl()!=base+path:raise ValueError('Unexpected destination')
                    data=response.read(MAX_BYTES+1)
                    if len(data)>MAX_BYTES:raise ValueError('Response exceeded size limit')
                    parsed=json.loads(data)
                    if not isinstance(parsed,dict):raise ValueError('Expected a JSON object')
                    observations.append({'path':path,'elapsed_ms':round((time.perf_counter()-started)*1000,2),'response':parsed})
                    return parsed
            except urllib.error.HTTPError as e:
                if e.code!=429 or attempt==2:raise
                time.sleep(2)
        raise RuntimeError('No response')
    ready=get('/health/ready')
    if ready.get('edition')!='public-demo':raise ValueError('This is not the separate public demo edition')
    checks=[]
    for case,expected in CASES.items():
        result=diagnostic(get('/api/demo/evaluate/'+case))
        passed=result['policy_outcome']==expected and result.get('revision')==1
        if case=='loading':passed=passed and result['requirements']==['supervisor-review']
        checks.append({'check':case,'expected':expected,'actual':result['policy_outcome'],'passed':passed})
    comparison=get('/api/demo/compare/staff/permit/staff')
    baseline=diagnostic(comparison.get('baseline'));proposed=diagnostic(comparison.get('proposed'))
    checks.append({'check':'session-only staff revision','passed':comparison.get('session_only') is True and baseline.get('revision')==1 and proposed.get('revision')==2 and baseline['policy_outcome']=='deny' and proposed['policy_outcome']=='permit'})
    unchanged=diagnostic(get('/api/demo/evaluate/staff'))
    checks.append({'check':'baseline isolation','passed':unchanged['policy_outcome']=='deny' and unchanged.get('revision')==1})
    return {'format':'placeauth.public-review.v1','observed_at':datetime.now(timezone.utc).isoformat(),'origin':base,'demo_version':ready.get('version'),'status':'passed' if all(x['passed'] for x in checks) else 'failed','checks':checks,'observations':observations,'scope':'Synthetic diagnostic exercise, not customer acceptance, conformance certification, production qualification or external validation by itself','latency_note':'Elapsed client observations include network and any retry delay; not a performance guarantee','action_authorized':False,'admission_granted':False}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--origin',type=origin,default='https://demo.placeauth.com')
    parser.add_argument('--out',type=Path,required=True,help='A new local JSON report; existing files are never overwritten')
    args=parser.parse_args()
    if args.out.exists():parser.error('Output already exists; choose a new report path')
    try:report=review(args.origin)
    except (OSError,ValueError,RuntimeError) as error:
        report={'format':'placeauth.public-review.v1','status':'incomplete','origin':args.origin,'error':str(error),'action_authorized':False,'admission_granted':False}
    with args.out.open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
    print(f"{report['status'].upper()}: {args.out}")
    return 0 if report['status']=='passed' else 1

if __name__=='__main__':raise SystemExit(main())
