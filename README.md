# TP4 — Calculatrice

Projet minimal de calculatrice en Python. Le pipeline Jenkins installe les
dépendances de développement, exécute Flake8 et pytest, puis construit une
image Docker.

Pour lancer les tests localement :

```powershell
python -m pip install -r requirements-dev.txt
python -m flake8 --exclude=.venv .
python -m pytest -v
```
