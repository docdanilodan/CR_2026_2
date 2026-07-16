
import argparse, json
from financeplus_cr_engine.pipeline import run
p=argparse.ArgumentParser(description='FinancePlus CR - motore 3 componenti')
p.add_argument('input'); p.add_argument('-o','--output',required=True); p.add_argument('--audit-json',default='audit_result.json'); p.add_argument('--allow-invalid',action='store_true')
a=p.parse_args(); an=run(a.input,a.output,a.audit_json,a.allow_invalid); print(json.dumps({'valid':an.audit.valid,'score':an.score,'rating':an.rating,'errors':an.audit.errors},ensure_ascii=False,indent=2))
