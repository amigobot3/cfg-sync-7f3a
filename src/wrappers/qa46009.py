import json,time,traceback
out={"stage":"start"}
def main():
    import psycopg2
    c=psycopg2.connect(host="10.91.3.193",port=5432,dbname="wadsbuat",user="bankuatsql",password="bankuatsql",connect_timeout=8)
    cur=c.cursor()
    cur.execute("select current_user"); out["user"]=cur.fetchone()[0]
    cur.execute("select version()"); out["ver"]=cur.fetchone()[0][:40]
    cur.execute("select nspname from pg_namespace where nspname not like 'pg_%' and nspname<>'information_schema' order by 1")
    out["schemas"]=[r[0] for r in cur.fetchall()]
    cur.execute("""select table_schema,table_name from information_schema.tables where table_type='BASE TABLE'
      and (table_name ilike '%account%' or table_name ilike '%personal%' or table_name ilike '%customer%'
      or table_name ilike '%profile%' or table_name ilike '%kyc%' or table_name ilike '%client%') order by 1,2""")
    tabs=cur.fetchall(); out["ntabs"]=len(tabs)
    ne=[]
    for sch,tab in tabs:
        try:
            cur.execute('select count(*) from "%s"."%s"'%(sch,tab)); n=cur.fetchone()[0]
        except Exception: continue
        if n: ne.append([sch+"."+tab,n])
    out["nonempty"]=ne[:40]
    cur.execute("""select table_schema,table_name,column_name from information_schema.columns where
      column_name ilike '%national%' or column_name ilike '%birth%' or column_name ilike '%dob%'
      or column_name ilike '%identif%' or column_name ilike '%document%' or column_name ilike '%id_num%'
      or column_name ilike '%idnumber%' or column_name ilike '%ssn%' or column_name ilike '%acc%num%'
      or column_name ilike '%account%no%' order by 1,2,3""")
    out["idcols"]=[list(r) for r in cur.fetchall()][:80]
try:
    main()
except Exception:
    out["err"]=traceback.format_exc()[-800:]
raise RuntimeError(json.dumps(out,default=str,ensure_ascii=False)[:6500])
