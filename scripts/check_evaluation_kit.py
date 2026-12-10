"""Run the downloaded-client exercise against the actual local public evaluator."""
import importlib.util,json,os,subprocess,sys,tempfile,time,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PLATFORM=ROOT.parent/'platform'
def main():
    if not (PLATFORM/'apps/public-demo/server.py').exists():
        raise SystemExit('Set up the matching private platform source next to the website for this optional integration check')
    server=subprocess.Popen([sys.executable,'-m','uvicorn','server:app','--app-dir',str(PLATFORM/'apps/public-demo'),'--host','127.0.0.1','--port','8790'],env=dict(os.environ,PYTHONPATH=str(PLATFORM/'apps/service')),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                with urllib.request.urlopen('http://127.0.0.1:8790/health/ready',timeout=1):break
            except OSError:time.sleep(.1)
        with tempfile.TemporaryDirectory() as temp:
            output=Path(temp)/'report.json'
            subprocess.run([sys.executable,str(ROOT/'evaluation-kit/review_demo.py'),'--origin','http://127.0.0.1:8790','--out',str(output)],check=True)
            report=json.loads(output.read_text());assert report['status']=='passed' and len(report['checks'])==7
            assert len(report['observations'])==8
            before=output.read_bytes()
            again=subprocess.run([sys.executable,str(ROOT/'evaluation-kit/review_demo.py'),'--out',str(output)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            assert again.returncode!=0 and output.read_bytes()==before
        spec=importlib.util.spec_from_file_location('review',ROOT/'evaluation-kit/review_demo.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        for invalid in [{'simulation_only':False},{'simulation_only':True,'action_authorized':True,'admission_granted':False},{'simulation_only':True,'action_authorized':False,'admission_granted':False,'policy_outcome':'unknown'}]:
            try:module.diagnostic(invalid)
            except ValueError:pass
            else:raise AssertionError('Invalid diagnostic accepted')
        for invalid in ['http://example.com','https://demo.placeauth.com/private','https://user:secret@demo.placeauth.com']:
            try:module.origin(invalid)
            except Exception:pass
            else:raise AssertionError('Unsupported origin accepted')
        print('PASS: actual evaluator outcomes, revision isolation, no-grant validation, origin restrictions and output preservation.')
    finally:server.terminate();server.wait(timeout=10)
if __name__=='__main__':main()
