import pytest
from mistakes_monitoring.core import *
def test_n_plus_1_count():
    posts=[{"author_id":1}]*50; assert fetch_authors_naive(posts,{1:"a"})[1]==51
def test_batched_two_queries():
    posts=[{"author_id":i%3} for i in range(50)]
    assert fetch_authors_batched(posts,{0:"a",1:"b",2:"c"})[1]==2
def test_pool_exhaustion():
    p=Pool(1); assert p.acquire() and p.acquire() is None
def test_pool_reuse_no_new_creation():
    p=Pool(2); p.acquire(); p.acquire(); p.release(); p.acquire(); assert p.created==2
def test_retry_cap_and_bounds():
    d=retry_delays(attempts=6,cap=8.0); assert len(d)==6 and all(0<=x<=8.0 for x in d)
def test_retry_deterministic_seed():
    assert retry_delays()==retry_delays()
def test_cache_aside_loads_once():
    c=CacheAside(lambda k:k.upper()); assert [c.get("a") for _ in range(3)]==["A"]*3 and c.loads==1
def test_quota_blocks_noisy_only():
    q=Quota(2); assert [q.allow("big") for _ in range(3)]==[True,True,False] and q.allow("small")
def test_percentile_p99_tail():
    assert percentile([100]*99+[10000],99)==100
    assert percentile(list(range(1,101)),99)==99
def test_percentile_empty_rejected():
    with pytest.raises(ValueError): percentile([],50)
def test_availability_math():
    assert availability(999,1000)==99.9
def test_alert_on_errors():
    assert golden_alert(100,0.05,0.5)["page"] is True
def test_no_alert_cpu_only():
    assert golden_alert(100,0.0,0.5,cpu=0.99)["page"] is False
def test_saturation_needs_errors():
    assert golden_alert(100,0.0,0.99)["page"] is False
    assert golden_alert(100,0.01,0.99)["page"] is True
def test_slow_page_probability():
    assert slow_page_probability(100,0.01)==0.634
def test_p99_latency_alert():
    assert "p99_latency" in golden_alert(2000,0.0,0.5)["reasons"]
