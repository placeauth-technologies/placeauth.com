"""Build a deterministic public reviewer kit, without private platform source or data."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
ROOT=Path(__file__).resolve().parents[1]
FILES=['README.md','review_demo.py','success-criteria.md','scenario-intake.csv','results-template.md']
def build():
    target=ROOT/'assets/PlaceAuth-Technical-Evaluation-Kit.zip'
    with ZipFile(target,'w',ZIP_DEFLATED) as archive:
        for name in FILES:
            item=ZipInfo('placeauth-evaluation-kit/'+name,date_time=(2026,12,9,0,0,0));item.compress_type=ZIP_DEFLATED;item.external_attr=0o100644<<16
            archive.writestr(item,(ROOT/'evaluation-kit'/name).read_bytes())
    with ZipFile(target) as archive:assert archive.testzip() is None
    return target
if __name__=='__main__':print(build())
