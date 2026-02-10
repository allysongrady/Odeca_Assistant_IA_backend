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


1 .PARTIE COLLECTE DES DONNEES
j'ai 2 scripts :
    1 . pour scraper facebook:
        je veux que tu l'optimise

    2 . j'utilise tweepy pour recuperer les info de x

et je veux que tu insere toutes ces infos (de x et facebook) dans un seul model de base de donnee, comme l'api de x retourne les ids des publications (posts) tu n'a a les comparer de ce qui existe dans la base de donnee si le post ayant cet id existe tu n'insere pas sinon tu insere (c pour eviter les doublons) et pour facebook a toi de chercher la maniere de marquer ou identifier si cet post a deja ete enregistrer dans la base de donnee .

mais j'insiste sur l'optimisation de l'api de facebook,la rapidite

mais apres cette collecte tu va faire un model d'intelligence artificielle:

2 INTELLIGENCE ARTIFICIELLE
    qui analyse la veracite de ces information et etre capable de tirer la conclusion d'apres les analyse des donnees colleecter
    ici aussi j'insiste sur l'optimisation , la rapidite

3 TECHNOLOGIE UTILISEE
    pour le backend utilise fastapi , pour les autres technologies je te laisse decider c qui son performat ou optimale

    
https://apps.mediabox.bi:8030/audit_odeca/api/V2/swagger/
https://apps.mediabox.bi:8030/realisations/statistiques_par_statut/