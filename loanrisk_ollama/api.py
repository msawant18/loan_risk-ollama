from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from .report import build_report

load_dotenv()
app=FastAPI(title='loanrisk-ollama', version='0.1.0')

class Req(BaseModel):
    csv: str='data/loans.csv'
    out: str='outputs/loan_report.md'

@app.post('/analyze')
def analyze(req: Req):
    try:
        path=build_report(req.csv, out_md=req.out)
        with open(path,'r',encoding='utf-8') as f:
            md=f.read()
        return {'report_markdown': md, 'path': path}
    except Exception as e:
        raise HTTPException(400, str(e))
