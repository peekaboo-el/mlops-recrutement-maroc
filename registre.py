import mlflow,joblib,pandas as pd,hashlib
from pathlib import Path
from train import cfg,datasets

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("Concours-Maroc")
client=mlflow.MlflowClient()
scores=pd.read_csv("reports/scores.csv")
best=scores.loc[scores.f1_validation.idxmax(),"modele"]
auto=scores[scores.modele.str.startswith("auto_")]
chosen=auto.loc[auto.f1_validation.idxmax(),"modele"] if len(auto) else None
sample=next(datasets())[0].head(3)
for row in scores.to_dict("records"):
    name=row.pop("modele")
    model=joblib.load("models/"+name+".joblib")
    with mlflow.start_run(run_name=name):
        mlflow.log_params(model[1].get_params())
        mlflow.log_metrics(row)
        mlflow.set_tag("sha256",hashlib.sha256(Path("data/concours.xlsx").read_bytes()).hexdigest())
        mlflow.log_artifact("params.yaml")
        if name=="foret": mlflow.log_artifacts("reports")
        if name not in ("logistique","foret",chosen): continue
        key="concours-"+("auto" if name==chosen else name)
        info=mlflow.sklearn.log_model(model,name="modele",registered_model_name=key,
            serialization_format="cloudpickle",input_example=sample,pip_requirements=["scikit-learn","pandas","numpy"])
        version=info.registered_model_version
        client.set_registered_model_alias(key,"candidat",version)
        if name==best and row["f1_validation"]>=cfg["seuil_f1"]:
            client.set_registered_model_alias(key,"production",version)
            print("Production locale",key,version)
if scores.f1_validation.max()<cfg["seuil_f1"]: raise SystemExit("Seuil F1 de validation non atteint")
