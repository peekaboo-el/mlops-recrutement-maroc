@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
set "MLFLOW_TRACKING_URI=sqlite:///mlflow.db"
start "Suivi MLflow" mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
start "Logistique" mlflow models serve -m models:/concours-logistique@candidat -p 8101 --env-manager local
start "AutoML" mlflow models serve -m models:/concours-auto@candidat -p 8102 --env-manager local
echo Attends le demarrage des deux API avant de continuer.
pause
python client.py
pause
