import json,socket,time,traceback
res={"host":socket.gethostname(),"t":time.strftime("%F %T")}
def tcp(h,p,to=3):
    s=socket.socket(); s.settimeout(to); t0=time.time()
    try:
        s.connect((h,p)); s.close(); return {"ok":True,"ms":int((time.time()-t0)*1000)}
    except Exception as e:
        return {"ok":False,"err":type(e).__name__+":"+str(e)[:40]}
tgt=[("10.91.3.193",5432),("10.91.3.117",9200),("10.91.3.191",15672),("10.91.3.192",80),("10.89.3.89",5432),("127.0.0.1",8515),("127.0.0.1",5000)]
for h,p in tgt: res["%s:%d"%(h,p)]=tcp(h,p)
try:
    import psycopg2
    c=psycopg2.connect(host="10.91.3.193",port=5432,dbname="wadsbuat",user="bankuatsql",password="bankuatsql",connect_timeout=4)
    cur=c.cursor(); cur.execute("select current_user"); res["pg"]=cur.fetchone()[0]
except Exception as e: res["pg_err"]=type(e).__name__+":"+str(e)[:60]
raise RuntimeError(json.dumps(res)[:1800])
