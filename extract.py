from pathlib import Path
import requests, zipfile
url="https://data.gov.ma/data/fr/dataset/8342b07a-93dc-4f9f-96be-e063cfe028d1/resource/b627d700-4680-4d38-8d6a-2e31ba5b101d/download/concours_etablissements.xlsx"
p=Path("data/concours.xlsx")
p.parent.mkdir(exist_ok=True)
if not p.exists():
    r=requests.get(url,timeout=120)
    r.raise_for_status()
    tmp=p.with_suffix(".part")
    tmp.write_bytes(r.content)
    if not zipfile.is_zipfile(tmp): raise ValueError("Téléchargement Excel invalide")
    tmp.replace(p)
print(p)
