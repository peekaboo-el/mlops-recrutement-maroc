from train import datasets,cols
import pandas as pd
splits=list(datasets())
assert "visites" not in cols and "populaire" not in cols
for x,y in splits:
    assert not x.isna().any().any()
    assert set(y)=={0,1}
    print(len(x),"annonces, part populaire",round(y.mean(),3))
s=pd.read_csv("reports/scores.csv")
assert s.f1_validation.max()>=__import__("train").cfg["seuil_f1"]
print(s[["modele","f1_validation","f1","precision","rappel"]].to_string(index=False))
