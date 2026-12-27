import pandas as pd
from pathlib import Path
import json, sqlite3, csv, xlsxwriter

def write(name,cols,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def save(name,title,segment,other,fields,metrics,rows,decision):
    names=['Month',segment,other]+fields
    write(name,names,rows)
    data=dict(title=title,segment=segment,other=other,fields=fields,metrics=metrics,rows=rows,decision=decision)
    Path(name+'.html').write_text(Path('template.txt').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(data)).replace('TITLE_HERE',title),encoding='utf8')
    dax=[]
    book=xlsxwriter.Workbook(name+'.xlsx')
    summary=book.add_worksheet('Overview')
    sheet=book.add_worksheet('Records')
    sheet.add_table(0,0,len(rows),len(names)-1,{'name':name,'data':rows,'columns':[{'header':x} for x in names],'style':'Table Style Medium 2'})
    sheet.freeze_panes(1,3);sheet.set_column(0,len(names)-1,19)
    navy=book.add_format(dict(bg_color='#103448',font_color='white',bold=True,font_size=16,valign='vcenter'))
    header=book.add_format(dict(bg_color='#087D72',font_color='white',bold=True))
    summary.hide_gridlines(2);summary.set_column(0,len(metrics),23)
    summary.merge_range(0,0,0,len(metrics),title+'  /  Synthetic case study',navy);summary.set_row(0,34)
    summary.merge_range(1,0,1,len(metrics),'Filter the Records table to change the visible total. Monthly results always use the full dataset.')
    summary.write_row(3,0,['Period']+[m[0] for m in metrics],header)
    periods=sorted(set(r[0] for r in rows))
    summary.write_column(4,0,['Visible total']+periods)
    for j,(label,a,b,unit) in enumerate(metrics,1):
        x=fields[a];y=fields[b] if b>=0 else None
        expression=f'SUM({name}[{x}])'
        if y:expression=f'DIVIDE({expression}, SUM({name}[{y}]))'
        dax.append(label+' = '+expression)
        fmt=book.add_format({'num_format':{'%':'0.0%','INR':'"INR " #,##0.00','n':'#,##0.00'}[unit],'font_color':'#07594E'})
        for k,period in enumerate(['All']+periods,4):
            part=[r for r in rows if period=='All' or r[0]==period]
            def amount(field):
                return f'SUBTOTAL(109,{name}[{field}])' if k==4 else f'SUMIF({name}[Month],$A{k+1},{name}[{field}])'
            expr=amount(x);v=sum(r[3+a] for r in part)
            if y:
                expr=f'IF({amount(y)}=0,"",{expr}/{amount(y)})'
                den=sum(r[3+b] for r in part);v=v/den if den else ''
            summary.write_formula(k,j,'='+expr,fmt,v)
    chart=book.add_chart({'type':'column'})
    chart.add_series({'categories':['Overview',5,0,4+len(periods),0],'values':['Overview',5,1,4+len(periods),1],'fill':{'color':'#087D72'}})
    chart.set_title({'name':metrics[0][0]+' by month'});chart.set_legend({'none':True});chart.set_size({'width':740,'height':300})
    summary.insert_chart(7+len(periods),0,chart);summary.freeze_panes(4,1);book.close()
    Path(name+'.dax').write_text('\n\n'.join(dax))
    print(name,len(rows),[sum(r[3+i] for r in rows) for i in range(len(fields))])

db=sqlite3.connect(':memory:')
for table in ['Orders','Inventory']:
    pd.read_csv(table+'.csv').to_sql(table,db,index=False)
sales=[list(r) for r in db.execute(Path('Sales.sql').read_text())]
assert len(sales)==192
save('Sales','AtliQ Hardware sales trends','Region','Category',['Net','Discounts','Refunds','Unfilled','Demand'],[['Net revenue',0,-1,'INR'],['Discount value',1,-1,'INR'],['Refund value',2,-1,'INR'],['Unfilled rate',3,4,'%']],sales,'Review storage availability in the West and compare discount costs by region. A 7% increase over fourth-quarter revenue is a planning target. Discounts and refunds are separate deductions.')
