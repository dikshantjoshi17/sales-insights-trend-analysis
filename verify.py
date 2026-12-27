import pandas as pd
from openpyxl import load_workbook
from pathlib import Path
def read(name):return pd.read_csv(name+'.csv')
for name in ['Sales']:
    wb=load_workbook(name+'.xlsx',data_only=True)
    df=read(name)
    assert wb['Records'].max_row==len(df)+1
    assert abs(wb['Overview']['B5'].value-df.iloc[:,3].sum()/1)<1e-7
    assert not df.isna().any().any()
    print(name,df.groupby(df.columns[1]).sum(numeric_only=True).iloc[:,:6])
s=read('Sales');q=s[s.Month>='2025-10'].Net.sum();print(q,q*1.07)
assert q==45148886
