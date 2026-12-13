from pathlib import Path
import time, joblib, yaml, sys
import pandas as pd
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score,precision_score,recall_score,confusion_matrix
from sklearn.base import clone

cfg=yaml.safe_load(Path("params.yaml").read_text())
cols=["administration","postes","delai","mois","jour"]
def datasets():
    d=pd.read_csv("data/base.csv")
    for mask in [d.annee<2024,d.annee==2024,d.annee==2025]:
        part=d.loc[mask]
        yield part[cols],part.populaire

def main():
    (x,y),(v,w),(t,u)=datasets()
    prep=ColumnTransformer([("admin",OneHotEncoder(handle_unknown="ignore",min_frequency=80,sparse_output=False),["administration"]),("num",StandardScaler(),cols[1:])])
    a=prep.fit_transform(x)
    b=prep.transform(v)
    rows=[]
    def measure(name,m,start):
        pipe=Pipeline([("prep",prep),("model",m)])
        pred=pipe.predict(t)
        path=Path("models")/(name+".joblib")
        joblib.dump(pipe,path,compress=3)
        tn,fp,fn,tp=confusion_matrix(u,pred).ravel()
        rows.append(dict(modele=name,f1_validation=f1_score(w,pipe.predict(v)),f1=f1_score(u,pred),precision=precision_score(u,pred,zero_division=0),rappel=recall_score(u,pred),tn=tn,fp=fp,fn=fn,tp=tp,secondes=time.time()-start,octets=path.stat().st_size))
        print(rows[-1],flush=True)
    Path("models").mkdir(exist_ok=True)
    for name,m in [("logistique",LogisticRegression(class_weight="balanced",max_iter=500)),("foret",RandomForestClassifier(n_estimators=cfg["arbres"],max_depth=12,class_weight="balanced",random_state=42,n_jobs=2))]:
        start=time.time()
        measure(name,m.fit(a,y),start)
    if "--auto" in sys.argv:
        from flaml import AutoML
        for budget in cfg["budgets"]:
            start=time.time()
            auto=AutoML()
            auto.fit(X_train=a,y_train=y.to_numpy(),X_val=b,y_val=w.to_numpy(),task="classification",metric="f1",time_budget=budget,estimator_list=["rf","extra_tree"],n_jobs=2,seed=42,verbose=0,mlflow_logging=False,retrain_full=False,eval_method="holdout")
            measure("auto_"+str(budget),auto.model.estimator,start)
    pd.DataFrame(rows).round(6).to_csv("reports/scores.csv",index=False)
    t.iloc[:1].to_json("reports/exemple.json",orient="records",force_ascii=False)
if __name__=="__main__": main()
