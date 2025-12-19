# Assistente Jud - Backend

Backend em Python (FastAPI) para suporte a peticao, defesa e fluxo administrativo de escritorio de advocacia.

## Como rodar

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API fica em `http://127.0.0.1:8000` e a docs em `http://127.0.0.1:8000/docs`.

## Configuracao

Crie um `.env` baseado em `.env.example`.