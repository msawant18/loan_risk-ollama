import argparse, os
from dotenv import load_dotenv
from .report import build_report

def main():
    load_dotenv()
    ap=argparse.ArgumentParser()
    ap.add_argument('--csv', default=None)
    ap.add_argument('--out', default='outputs/loan_report.md')
    a=ap.parse_args()
    csv_path=a.csv or os.getenv('DEFAULT_CSV','data/loans.csv')
    path=build_report(csv_path, out_md=a.out)
    print('Report written to', path)

if __name__=='__main__':
    main()
