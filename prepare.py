import pandas as pd
from pathlib import Path
Path("reports").mkdir(exist_ok=True)
d=pd.read_excel("data/concours.xlsx").rename(columns={"Administration":"administration","عدد المناصب":"postes","تاريخ النشر":"date","Date de publication":"date","آخر أجل لإيداع الترشيحات":"limite","Dernier délai de dépôt":"limite","عدد الزيارات":"visites","Nombre de visites":"visites"})
d=d.drop_duplicates().copy()
for c in ["date","limite"]:
    d[c]=pd.to_datetime(d[c],format="mixed",errors="coerce",utc=True).dt.tz_localize(None).dt.normalize()
for c in ["visites","postes"]: d[c]=pd.to_numeric(d[c],errors="coerce")
d=d.loc[d.date.between("2012-07-01","2025-09-30") & (d.visites>=0) & (d.postes>0)].copy()
d["delai"]=(d.limite-d.date).dt.days
d.loc[~d.delai.between(0,365),"delai"]=-1
d["administration"]=d.administration.fillna("Inconnue").str.strip()
d["mois"]=d.date.dt.month
d["jour"]=d.date.dt.weekday
d["trimestre"]=d.date.dt.to_period("Q")
# Le trimestre sert à construire la vérité observée, jamais à entraîner le modèle comme entrée.
d["populaire"]=(d.visites>d.groupby("trimestre").visites.transform("quantile",q=.75)).astype(int)
d.groupby("trimestre").visites.agg(["size","median",lambda x:x.quantile(.75)]).rename(columns={"<lambda_0>":"seuil"}).to_csv("reports/trimestres.csv")
d["annee"]=d.date.dt.year
d[["administration","postes","delai","mois","jour","annee","populaire"]].sort_values("annee").to_csv("data/base.csv",index=False)
print(d.groupby("annee").populaire.agg(["size","mean"]))
