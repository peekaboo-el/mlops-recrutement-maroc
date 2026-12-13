@echo off
setlocal
cd /d "%~dp0"
set "TEMP=%CD%\.cache"
set "TMP=%TEMP%"
set "PIP_CACHE_DIR=%TEMP%\pip"
set "PREFECT_HOME=%TEMP%\prefect"
set "DVC_NO_ANALYTICS=1"
set "PREFECT_SERVER_ANALYTICS_ENABLED=false"
set "MLFLOW_TRACKING_URI=sqlite:///mlflow.db"
if not exist ".cache" mkdir ".cache"
if not exist ".venv\Scripts\python.exe" (
  py -3.11 -m venv .venv || goto fail
)
call .venv\Scripts\activate.bat || goto fail
if /I "%~1"=="complet" goto full
python -m pip install -r rapide.txt || goto fail
python extract.py || goto fail
python prepare.py || goto fail
python train.py || goto fail
python verifier.py || goto fail
goto demo
:full
git --version || goto fail
if not exist ".git" git init || goto fail
python -m pip install -r requirements.txt || goto fail
python extract.py || goto fail
dvc add data/concours.xlsx || goto fail
python workflow.py || goto fail
python verifier.py || goto fail
:demo
python demo.py || goto fail
start "" Concours.html
echo Termine.
pause
exit /b 0
:fail
echo Erreur. Consulte le message ci-dessus.
pause
exit /b 1
