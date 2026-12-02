# CI/CD Demo — Flask on AWS Ubuntu

## Local setup (Windows PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -v
python -m flask --app app run
```
Open http://127.0.0.1:5000/ and http://127.0.0.1:5000/health.

## GitHub Actions secrets
- EC2_HOST: EC2 public IPv4 address
- EC2_USER: ubuntu
- EC2_SSH_KEY: private deployment SSH key
- EC2_KNOWN_HOSTS: verified SSH known_hosts entry

Never commit private keys, passwords, tokens, .env, or .pem files.
