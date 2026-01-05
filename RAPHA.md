<!-- INSTALLATION GLOBALE -->
python -m venv .venv
source .venv/bin/activate
pip install uv
uv sync
uv add django


pip install --upgrade uv

uvicorn audit_odecaBack.asgi:application --lifespan off --reload --port 8000
<!-- locust -f locustfile.py --host http://127.0.0.1:8000 -->
locust -f locustfile.py --host https://metebusiness.com:6780

https://pypi.org/project/drf-flex-fields/