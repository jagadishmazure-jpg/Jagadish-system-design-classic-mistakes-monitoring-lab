"""Ten classic mistakes + monitoring. By Aventure Cloud. Offline simulation."""
import math, random

def fetch_authors_naive(posts, author_table):
    """N+1: one query for posts, then one per author."""
    queries=1; out=[]
    for p in posts:
        queries+=1; out.append(author_table[p["author_id"]])
    return out, queries

def fetch_authors_batched(posts, author_table):
    """One posts query + one IN (...) author query."""
    ids={p["author_id"] for p in posts}
    return [author_table[p["author_id"]] for p in posts], 2 if ids else 1

class Pool:
    """Reuse expensive connections instead of creating one per request."""
    def __init__(self,size=2):
        self.size=size; self.in_use=0; self.created=0
    def acquire(self):
        if self.in_use>=self.size: return None  # exhausted: caller must wait or shed
        self.in_use+=1
        if self.created<self.size: self.created+=1
        return f"conn-{self.in_use}"
    def release(self):
        if self.in_use>0: self.in_use-=1

def retry_delays(attempts=4, base=1.0, cap=8.0, seed=7):
    """Exponential backoff with full jitter, hard attempt cap (anti retry-storm)."""
    rng=random.Random(seed)
    return [round(rng.uniform(0, min(cap, base*(2**i))),3) for i in range(attempts)]

class CacheAside:
    def __init__(self, loader):
        self.loader=loader; self.cache={}; self.loads=0
    def get(self,key):
        if key not in self.cache:
            self.loads+=1; self.cache[key]=self.loader(key)
        return self.cache[key]

class Quota:
    """Per-tenant limit so one noisy neighbor cannot starve the rest."""
    def __init__(self, per_tenant=3):
        self.per_tenant=per_tenant; self.used={}
    def allow(self,tenant):
        if self.used.get(tenant,0)>=self.per_tenant: return False
        self.used[tenant]=self.used.get(tenant,0)+1; return True

def percentile(values,p):
    if not values: raise ValueError("empty")
    s=sorted(values); k=math.ceil(p/100*len(s))-1
    return s[max(0,min(k,len(s)-1))]

def availability(up_minutes,total_minutes):
    return round(100*up_minutes/total_minutes,3)

def golden_alert(latency_p99_ms, error_rate, saturation, cpu=0.0):
    """Alert on user-felt symptoms, not on a busy-but-fine CPU."""
    reasons=[]
    if error_rate>0.02: reasons.append("error_rate")
    if latency_p99_ms>1000: reasons.append("p99_latency")
    if saturation>0.95 and error_rate>0.005: reasons.append("saturation_with_errors")
    return {"page":bool(reasons),"reasons":reasons}  # cpu alone never pages

def slow_page_probability(calls=100, p_slow=0.01):
    return round(1-(1-p_slow)**calls,3)
