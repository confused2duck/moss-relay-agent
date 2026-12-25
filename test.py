import tempfile, pathlib
from relay import Relay,local_fixture
with tempfile.TemporaryDirectory() as root:
 path=pathlib.Path(root)/"relay.sqlite"
 r=Relay(path);key=r.create({"subject":"Synthetic case","notes":"No logs"});assert r.advance(key,local_fixture)["stage"]==1;r.close()
 r=Relay(path);assert r.state(key)["stage"]==1
 def fail(*x):raise RuntimeError("simulated interruption")
 try:r.advance(key,fail)
 except RuntimeError:pass
 assert r.state(key)["stage"]==1
 assert r.advance(key,local_fixture)["stage"]==2
 assert r.advance(key,local_fixture)["status"]=="AWAITING_HUMAN_REVIEW"
 assert len(r.advance(key,local_fixture)["results"])==3
 assert all(x["ttft_ms"] is None for x in r.state(key)["results"])
 r.close()
print("7 recovery and no-fabricated-latency checks passed; local fixture only")
