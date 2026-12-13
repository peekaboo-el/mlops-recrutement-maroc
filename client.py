import requests, time, json, statistics
from pathlib import Path
example=json.loads(Path("reports/exemple.json").read_text(encoding="utf8"))
for port in [8101,8102]:
    url=f"http://127.0.0.1:{port}/invocations"
    times=[]
    for i in range(11):
        start=time.perf_counter()
        r=requests.post(url,json={"dataframe_records":example},timeout=20)
        r.raise_for_status()
        if i: times.append((time.perf_counter()-start)*1000)
    print(port,r.json(),"médiane (ms)",round(statistics.median(times),2))
    bad=requests.post(url,json={"dataframe_records":[{"postes":1}]},timeout=20)
    assert 400<=bad.status_code<500,bad.text
    print("Requête incomplète rejetée",bad.status_code)
