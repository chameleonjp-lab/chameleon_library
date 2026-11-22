"""Reproduce Fig.4b's simple-regression summary from extracted public data.

Python standard library only. Read-only by default; pass --output to save a JSON
report. The inputs preserve the original XLSX numeric strings and missing cells.
This is a check of a published result's body-region correspondence, not a new
experiment or a replication of the article's complete multimodel analysis.
"""
from pathlib import Path
import argparse
import hashlib
import json
import math

BASE = Path(__file__).resolve().parent

def beta_fraction(a, b, x):
    # Continued fraction for the incomplete beta function (Lentz recurrence).
    tiny = 1e-300
    qab, qap, qam = a+b, a+1, a-1
    c, d = 1.0, 1-qab*x/qap
    if abs(d)<tiny:d=tiny
    d=1/d;h=d
    for m in range(1,10001):
        m2=2*m
        aa=m*(b-m)*x/((qam+m2)*(a+m2))
        d=1+aa*d
        if abs(d)<tiny:d=tiny
        c=1+aa/c
        if abs(c)<tiny:c=tiny
        d=1/d;h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
        d=1+aa*d
        if abs(d)<tiny:d=tiny
        c=1+aa/c
        if abs(c)<tiny:c=tiny
        d=1/d;change=d*c;h*=change
        if abs(change-1)<3e-14:return h
    raise ArithmeticError("Incomplete beta did not converge")

def regularized_beta(x,a,b):
    if x<=0:return 0.0
    if x>=1:return 1.0
    front=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    if x<(a+1)/(a+b+2):return front*beta_fraction(a,b,x)/a
    return 1-front*beta_fraction(b,a,1-x)/b

def simple_regression(rows,key):
    pairs=[(float(r[key]),float(r['testosterone_ng_ml'])) for r in rows if r['selected']]
    n=len(pairs);xm=sum(x for x,y in pairs)/n;ym=sum(y for x,y in pairs)/n
    sxx=sum((x-xm)**2 for x,y in pairs);syy=sum((y-ym)**2 for x,y in pairs)
    sxy=sum((x-xm)*(y-ym) for x,y in pairs)
    slope=sxy/sxx;r2=sxy*sxy/sxx/syy;df=n-2;f=r2/(1-r2)*df
    p=regularized_beta(df/(df+f),df/2,.5)
    return {'n':n,'slope':slope,'intercept':ym-slope*xm,'r_squared':r2,'f':f,'f_df_numerator':1,'f_df_denominator':df,'two_sided_p':p}

def calculate(input_path):
    raw=input_path.read_bytes();source=json.loads(raw);rows=source['rows']
    if len(rows)!=33 or sum(r['selected'] for r in rows)!=13:raise ValueError('Unexpected dataset size')
    result={'article_doi':source['article_doi'],'data_doi':source['doi'],'input_path':str(input_path.relative_to(BASE)),'input_sha256':hashlib.sha256(raw).hexdigest(),'original_xlsx_sha256':source['xlsx_sha256'],'row_rule':'Select rows with numeric C, AA and AH; all 20 omitted color rows remain null; no imputation.','method':'Ordinary least squares with intercept. F=R²/(1−R²)×(n−2); two-sided t-equivalent p from regularized incomplete beta. No predictor standardization needed for R², F, p.','head':simple_regression(rows,'head_max_brightening_speed'),'stripe':simple_regression(rows,'stripe_max_brightening_speed'),'published':{'figure':'Fig.4b, author advance PDF p.8','axis':'Max head brightening speed (normalized)','r_squared':.37,'p':.028,'text_f':6.42,'text_f_df':[1,11]},'interpretation':'Published simple-regression summary reproduces with head column AH, not stripe column AA. Text p.7 still says stripe. This does not establish author intent or reproduce supplementary multimodel Table8.','independent_experiments_added':0,'selected_rows':[{'xlsx_row':r['xlsx_row'],'animal_id':r['animal_id']} for r in rows if r['selected']]}
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=BASE/'evidence/ligon-regression-inputs.json')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args();result=calculate(args.input.resolve())
    rendered=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output:args.output.write_text(rendered,encoding='utf-8')
    print(rendered)

if __name__=='__main__':main()
