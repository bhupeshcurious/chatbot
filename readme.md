python -m venv venv
cmd->
.\venv\Scripts\activate.bat
powershell->
.\venv\Scripts\Activate.ps1

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

pip install -r requirements.txt