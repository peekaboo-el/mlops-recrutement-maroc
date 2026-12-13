import json,joblib,pandas as pd
from pathlib import Path
from train import datasets
p=joblib.load("models/logistique.joblib")
(x,_),_,(t,_)=datasets()
ref=pd.DataFrame(dict(administration=sorted(x.administration.unique()),postes=1,delai=14,mois=1,jour=0))
base=dict(zip(ref.administration,p.decision_function(ref)))
weights=p[1].coef_[0,-4:]/p[0].named_transformers_["num"].scale_
for row,s in zip(t.itertuples(),p.decision_function(t)):
    if row.administration in base:
        assert abs(base[row.administration]+weights@[row.postes-1,row.delai-14,row.mois-1,row.jour]-s)<1e-7
html=Path("interface.txt").read_text(encoding="utf8")
Path("Concours.html").write_text(html.replace("BASE_JSON",json.dumps(base).replace("</","<\\/")).replace("COEF_JSON",json.dumps(weights.tolist())),encoding="utf8")
