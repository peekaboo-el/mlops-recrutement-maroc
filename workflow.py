from prefect import flow,task
from pathlib import Path
import subprocess,sys,os
from train import cfg
import pandas as pd

@task(log_prints=True)
def execute(cmd):
    subprocess.run(cmd,check=True)

@task
def control():
    f1=pd.read_csv("reports/scores.csv").f1_validation.max()
    if f1<cfg["seuil_f1"]: raise ValueError(f"Validation refusée, F1={f1}")
    return f1

@flow(name="Concours-Maroc")
def pipeline():
    os.chdir(Path(__file__).resolve().parent)
    execute([sys.executable,"extract.py"])
    execute(["dvc","repro"])
    control()
    execute([sys.executable,"registre.py"])

if __name__=="__main__":
    if "--planifier" in sys.argv:
        from prefect.schedules import Cron
        pipeline.serve(name="hebdomadaire",schedule=Cron("0 8 * * 1",timezone="Africa/Casablanca"))
    else: pipeline()
