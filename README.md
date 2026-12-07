# API REST (`cinebase`)

Est développée avec : **FastAPI**, **Pydantic**, **SQLite**
La base permet de gérer un catalogue de films, acteurs, genres, castings, pays, lieux de production, utilisateurs, watchlists et listes personnelles.

En plus d'y porter un intérêt personnel, et d'être un thème universel, le choix du cinéma s'explique par le fait que ce thème se prête très bien à un modèle relationnel permettant ainsi d'expérimenter la gestion de plusieurs entités liées, les jointures SQL, l'intégrité référentielle ainsi que la conception d'une API REST complète avec FastAPI et Pydantic.

## Architecture du projet :

Le projet suit une séparation qui est la suivante :

* `database.py` : création de la base SQLite (`cinebase`), définition des tables et fonction `obtenir_connexion()`
* `crud.py` : fonctions d'accès aux données (requêtes SQL `SELECT`, `INSERT`, `UPDATE`, `DELETE`, jointures et gestion des tables de liaison)
* `queries.py` : sert d'alimentation initiale de la base
* `main.py` : définition de l'application FastAPI, des modèles Pydantic, et des routes HTTP (`GET`, `POST`, `PUT`, `DELETE`).

## Installation et lancement :

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# .venv\Scripts\activate   # Windows

pip install fastapi uvicorn pydantic

python database.py
python queries.py  # Optionnel : insère des données de test

uvicorn main:app --reload
```

Interface de test  : `http://127.0.0.1:8000/docs`
