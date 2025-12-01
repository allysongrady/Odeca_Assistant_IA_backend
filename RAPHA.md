<!-- INSTALLATION GLOBALE -->
python -m venv .venv
source .venv/bin/activate
pip install uv
uv sync
uv add django


pip install --upgrade uv