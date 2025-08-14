# MC Exporter

Exporta dados de uma Data Extension (Salesforce Marketing Cloud) para CSV.

## Setup rápido
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edite o .env com suas credenciais
python -m mc_exporter.cli run
```
