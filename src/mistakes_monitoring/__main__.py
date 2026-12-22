from .core import *
def main():
    posts=[{"id":i,"author_id":i%5} for i in range(50)]
    authors={i:f"author-{i}" for i in range(5)}
    print("Step 1 naive N+1 queries:", fetch_authors_naive(posts,authors)[1])
    print("Step 2 batched queries:", fetch_authors_batched(posts,authors)[1])
    pool=Pool(2); a=pool.acquire(); b=pool.acquire()
    print("Step 3 pool exhausted returns None:", pool.acquire() is None, "created:", pool.created)
    pool.release(); print("Step 4 pool reuse after release:", pool.acquire() is not None, "created still:", pool.created)
    print("Step 5 retry delays capped+jittered:", retry_delays())
    cache=CacheAside(lambda k:f"value-{k}")
    [cache.get("menu") for _ in range(5)]
    print("Step 6 cache-aside loads for 5 reads:", cache.loads)
    q=Quota(3); results=[q.allow("big-tenant") for _ in range(5)]
    print("Step 7 noisy-neighbor quota:", results, "other tenant ok:", q.allow("small-tenant"))
    lat=[100]*99+[10000]
    print("Step 8 mean ms:", round(sum(lat)/len(lat),1), "p50:", percentile(lat,50), "p99:", percentile(lat,99))
    print("Step 9 slow-page probability 100 calls @1%:", slow_page_probability())
    print("Step 10 availability % (43m down / 30d):", availability(30*24*60-43,30*24*60))
    print("Step 11 healthy golden signals:", golden_alert(300,0.001,0.6,cpu=0.85))
    print("Step 12 user-felt errors page:", golden_alert(300,0.05,0.6))
    print("Step 13 saturation+errors page:", golden_alert(300,0.01,0.99))
    print("Step 14 cpu-only does not page:", golden_alert(300,0.001,0.6,cpu=0.99)["page"])
if __name__=="__main__": main()
