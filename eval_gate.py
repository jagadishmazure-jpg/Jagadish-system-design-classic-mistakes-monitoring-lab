import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from mistakes_monitoring.core import *
q=Quota(2); [q.allow("big") for _ in range(2)]
assert q.allow("big") is False and q.allow("small") is True
print("PASS noisy neighbor capped, others unaffected")
d=retry_delays(attempts=4); assert len(d)==4 and max(d)<=8.0
print("PASS retry storm bounded by attempt cap + backoff + jitter")
p=Pool(1); p.acquire(); assert p.acquire() is None
print("PASS pool exhaustion sheds instead of unbounded creation")
assert golden_alert(100,0.0,0.5,cpu=0.99)["page"] is False
print("PASS cpu-only signal does not page a human")
assert golden_alert(100,0.05,0.5)["page"] is True
print("PASS user-felt error rate pages")
print("EVAL GATE: PASS")
