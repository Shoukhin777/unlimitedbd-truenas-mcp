# Created and owned by Shoukhin.

PATHS=["system.info","pool.query"]
import json,subprocess
from pathlib import Path
from collections import Counter
MAX_RESPONSE=2*1024*1024
def label(v,maxlen=256):
    if not isinstance(v,str) or not v.strip() or len(v)>maxlen:raise ValueError("invalid text field")
    return v
class FixtureSource:
    def __init__(self,path,allowed):
        with Path(path).open("rb") as f:raw=f.read(MAX_RESPONSE+1)
        if len(raw)>MAX_RESPONSE:raise ValueError("fixture too large")
        d=json.loads(raw.decode("utf-8"))
        if not isinstance(d,dict) or set(d)!=set(allowed):raise ValueError("fixture methods must match allowlist")
        self.data=d
    def get(self,method):
        if method not in self.data:raise ValueError("method not allowlisted")
        return self.data[method]
class MidcltSource:
    def __init__(self,executable):
        p=Path(executable).resolve(strict=True)
        if not p.is_file() or p.name!="midclt":raise ValueError("trusted local midclt required")
        self.executable=str(p)
    def get(self,method):
        if method not in PATHS:raise ValueError("method not allowlisted")
        try:
            r=subprocess.run([self.executable,"call",method],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=10,check=True)
            if len(r.stdout)>MAX_RESPONSE:raise ValueError("middleware response exceeds limit")
            return json.loads(r.stdout.decode("utf-8"))
        except (OSError,ValueError,subprocess.SubprocessError,UnicodeError):raise ValueError("approved middleware query failed") from None
def version(src):
    d=src.get(PATHS[0])
    if not isinstance(d,dict):raise ValueError("invalid version response")
    return {"version":label(d.get("version"))}
def pools(src):
    d=src.get(PATHS[1])
    if not isinstance(d,list) or len(d)>10000 or any(not isinstance(x,dict) for x in d):raise ValueError("invalid pool inventory")
    counts=Counter();healthy=unhealthy=unknown=0
    known={"ONLINE","DEGRADED","FAULTED","OFFLINE","UNAVAIL","REMOVED","SUSPENDED"}
    for x in d:
        status=x.get("status")
        counts[status if isinstance(status,str) and status in known else "UNKNOWN"]+=1
        v=x.get("healthy")
        if v is True:healthy+=1
        elif v is False:unhealthy+=1
        else:unknown+=1
    return {"pool_count":len(d),"status_counts":dict(sorted(counts.items())),"healthy_count":healthy,"unhealthy_count":unhealthy,"unknown_health_count":unknown}
