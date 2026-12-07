from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


# IMPORTS DEPUIS crud.py


from crud import (
    # FILM
    recuperer_film_par_id,
    ajouter_film,
    modifier_film,
    supprimer_film,
    # ACTEUR
    ajouter_acteur,
    modifier_acteur,
    recuperer_acteur_par_id,
    recuperer_acteurs,
    supprimer_acteur,
    # GENRE
    ajouter_genre,
    modifier_genre,
    recuperer_genre,
    recuperer_genre_par_id,
    supprimer_genre,
    # FILM_GENRE
    associer_genre_film,
    recuperer_genres_du_film,
    recuperer_films_par_genre,
    supprimer_genre_film,
    # CASTING
    associer_acteur_film,
    recuperer_casting_film,
    recuperer_films_de_acteur,
    modifier_nom_personnage,
    supprimer_acteur_casting,
    # PAYS
    supprimer_pays,
    recuperer_pays,
    recuperer_pays_par_id,
    ajouter_pays,
    # FILM_PAYS_PRODUCTION
    associer_pays_film,
    recuperer_pays_du_film,
    recuperer_films_par_pays,
    supprimer_pays_film,
    # LIEU_PRODUCTION
    ajouter_lieu_production,
    recuperer_lieux_du_film,
    supprimer_lieu_production,
    # UTILISATEUR
    recuperer_utilisateurs,
    recuperer_utilisateur_par_id,
    ajouter_utilisateur,
    modifier_mot_de_passe_utilisateur,
    supprimer_utilisateur,
    # WATCHLIST
    ajouter_film_watchlist,
    supprimer_film_watchlist,
    recuperer_watchlist_utilisateur,
    # LISTE_PERSO
    creer_liste_perso,
    recuperer_listes_utilisateur,
    supprimer_liste_perso,
    modifier_liste_perso,
)

# Instance principale de l'API FastAPI
app = FastAPI()


# Route d'accueil pour vérifier que l'API répond
@app.get("/")
def read_root():
    return {"message": "Bienvenue sur notre API REST"}


# TABLE FILM : consultation, création, modification et suppression d'un film


@app.get("/films/{id_film}")
def voir_film(id_film: int):
    film = recuperer_film_par_id(id_film)
    return {"film": film}


# Champs obligatoires pour ajouter un film via l'API
class FilmCreate(BaseModel):
    titre_film: str
    realisateur: str
    date_de_sortie: int
    note: int
    duree: int
    budget: int


@app.post("/films")
def creer_film(film: FilmCreate):
    ajouter_film(
        titre_film=film.titre_film,
        realisateur=film.realisateur,
        date_de_sortie=film.date_de_sortie,
        note=film.note,
        duree=film.duree,
        budget=film.budget,
    )
    return {"message": "Film ajouté avec succès", "donnees_reçues": film}


# Schéma de mise à jour avec champs optionnels
class FilmUpdate(BaseModel):
    titre_film: Optional[str] = None
    realisateur: Optional[str] = None
    date_de_sortie: Optional[int] = None
    note: Optional[int] = None
    duree: Optional[int] = None
    budget: Optional[int] = None


@app.put("/films/{id_film}")
def mettre_a_jour_film(id_film: int, film: FilmUpdate):
    modifier_film(
        id_film=id_film,
        titre_film=film.titre_film,
        realisateur=film.realisateur,
        date_de_sortie=film.date_de_sortie,
        note=film.note,
        duree=film.duree,
        budget=film.budget,
    )
    return {"message": f"Le film numéro {id_film} a bien été mis à jour !", "nouveaux_details": film}


@app.delete("/films/{id_film}")
def effacer_film(id_film: int):
    supprimer_film(id_film)
    return {"message": f"Le film numéro {id_film} a été supprimé avec succès."}


# TABLE ACTEUR : gestion des fiches acteurs


@app.get("/acteurs")
def lister_acteur():
    acteurs = recuperer_acteurs()
    return {"acteurs": acteurs}


@app.get("/acteurs/{id_acteur}")
def voir_acteur_par_id(id_acteur: int):
    acteur = recuperer_acteur_par_id(id_acteur)
    return {"acteur": acteur}


class ActorCreate(BaseModel):
    nom: str
    prenom: str
    date_naissance: str
    biographie: str
    photo_url: str


class ActorUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    date_naissance: Optional[str] = None
    biographie: Optional[str] = None
    photo_url: Optional[str] = None


@app.post("/acteurs")
def creer_acteur(acteur: ActorCreate):
    ajouter_acteur(
        nom=acteur.nom,
        prenom=acteur.prenom,
        date_naissance=acteur.date_naissance,
        biographie=acteur.biographie,
        photo_url=acteur.photo_url,
    )
    return {"message": "Acteur ajouté avec succès", "donnees_reçues": acteur}


@app.put("/acteurs/{id_acteur}")
def mettre_a_jour_acteur(id_acteur: int, acteur: ActorUpdate):
    modifier_acteur(
        id_acteur=id_acteur,
        nom=acteur.nom,
        prenom=acteur.prenom,
        date_naissance=acteur.date_naissance,
        biographie=acteur.biographie,
        photo_url=acteur.photo_url,
    )

    return {"message": "Acteur mis à jour avec succès", "acteur": acteur}


@app.delete("/acteurs/{id_acteur}")
def supprimer_un_acteur(id_acteur: int):
    supprimer_acteur(id_acteur)
    return {"message": f"L'acteur numéro {id_acteur} a été supprimé avec succès."}


# TABLE GENRE : gestion des genres cinématographiques


@app.get("/genres")
def lister_genres():
    genres = recuperer_genre()
    return {"genres": genres}


@app.get("/genres/{id_genre}")
def voir_genre_par_id(id_genre: int):
    genre = recuperer_genre_par_id(id_genre)
    return {"genre": genre}


class GenreCreate(BaseModel):
    nom_genre: str


class GenreUpdate(BaseModel):
    nom_genre: Optional[str] = None


@app.post("/genres")
def creer_genre(genre: GenreCreate):
    ajouter_genre(nom_genre=genre.nom_genre)
    return {"message": "Genre créé avec succès", "genre": genre}


@app.put("/genres/{id_genre}")
def mettre_a_jour_genre(id_genre: int, genre: GenreUpdate):
    modifier_genre(id_genre=id_genre, nom_genre=genre.nom_genre)
    return {"message": f"Le genre numéro {id_genre} a été mis à jour avec succès.", "genre": genre}


@app.delete("/genres/{id_genre}")
def supprimer_un_genre(id_genre: int):
    supprimer_genre(id_genre)
    return {"message": f"Le genre numéro {id_genre} a été supprimé avec succès."}


# TABLE FILM_GENRE : Liens entre films et genres (un film peut avoir plusieurs genres et inversement)


@app.get("/films/{id_film}/genres")
def lister_genres_dun_film(id_film: int):
    genres = recuperer_genres_du_film(id_film)
    return {"id_film": id_film, "genres": genres}


@app.get("/genres/{id_genre}/films")
def lister_films_dun_genre(id_genre: int):
    films = recuperer_films_par_genre(id_genre)
    return {"id_genre": id_genre, "films": films}


@app.post("/films/{id_film}/genres/{id_genre}")
def associer_film_a_genre(id_film: int, id_genre: int):
    associer_genre_film(id_film=id_film, id_genre=id_genre)
    return {"message": f"Le film {id_film} a bien été associé au genre {id_genre}."}


@app.delete("/films/{id_film}/genres/{id_genre}")
def supprimer_association_film_genre(id_film: int, id_genre: int):
    supprimer_genre_film(id_film=id_film, id_genre=id_genre)
    return {"message": f"L'association entre le film {id_film} et le genre {id_genre} a été supprimée."}


# TABLE CASTING : associations films/acteurs et rôles joués


@app.get("/films/{id_film}/casting")
def recuperer_casting_dun_film(id_film: int):
    recuperer_c = recuperer_casting_film(id_film)
    return {"id_film": id_film, "casting": recuperer_c}


@app.get("/acteurs/{id_acteur}/films")
def recuperer_films_dun_acteur(id_acteur: int):
    recuperer_a = recuperer_films_de_acteur(id_acteur)
    return {"id_acteur": id_acteur, "films": recuperer_a}


class CastingCreate(BaseModel):
    nom_personnage: str


@app.post("/films/{id_film}/acteurs/{id_acteur}")
def associer_acteur_a_un_film(id_film: int, id_acteur: int, casting: CastingCreate):
    associer_acteur_film(
        id_film=id_film,
        id_acteur=id_acteur,
        nom_personnage=casting.nom_personnage,
    )
    return {"message": f"L'acteur {id_acteur} a bien été ajouté au film {id_film} dans le rôle de {casting.nom_personnage}."}


class UpdatePersonnage(BaseModel):
    nom_personnage: str


@app.put("/films/{id_film}/acteurs/{id_acteur}")
def mettre_a_jour_nom_personnage(id_film: int, id_acteur: int, classe: UpdatePersonnage):
    modifier_nom_personnage(
        id_film=id_film,
        id_acteur=id_acteur,
        nouveau_nom_personnage=classe.nom_personnage,
    )
    return {"message": "Nom du personnage mis à jour avec succès"}


@app.delete("/films/{id_film}/acteurs/{id_acteur}")
def supprimer_un_acteur_casting(id_film: int, id_acteur: int):
    supprimer_acteur_casting(id_film=id_film, id_acteur=id_acteur)
    return {"message": f"L'association entre le film {id_film} et l'acteur {id_acteur} a été supprimée."}


# TABLE PAYS : gestion des pays de production


@app.get("/pays")
def lister_pays():
    recuperer = recuperer_pays()
    return {"pays": recuperer}


@app.get("/pays/{id_pays}")
def afficher_pays_par_id(id_pays: int):
    recuperer = recuperer_pays_par_id(id_pays)
    return {"pays": recuperer}


class PaysCreate(BaseModel):
    nom: str
    code_ISO: str
    annee_debut: int
    annee_fin: Optional[int] = None
    existe: bool


@app.post("/pays")
def ajouter_un_pays(classe: PaysCreate):
    ajouter_pays(
        nom=classe.nom,
        code_ISO=classe.code_ISO,
        annee_debut=classe.annee_debut,
        annee_fin=classe.annee_fin,
        existe=classe.existe,
    )
    return {"message": f"Le pays portant le nom {classe.nom} a bien été créé"}


@app.delete("/pays/{id_pays}")
def supprimer_un_pays(id_pays: int):
    supprimer_pays(id_pays)
    return {"message": f"Le pays numéro {id_pays} a été supprimé avec succès."}


# TABLE FILM_PAYS_PRODUCTION : associations films et pays de production


@app.get("/films/{id_film}/pays")
def lister_pays_du_film(id_film: int):
    pays = recuperer_pays_du_film(id_film)
    return {"id_film": id_film, "pays": pays}


@app.get("/pays/{id_pays}/films")
def lister_films_dun_pays(id_pays: int):
    films = recuperer_films_par_pays(id_pays)
    return {"id_pays": id_pays, "films": films}


@app.post("/films/{id_film}/pays/{id_pays}")
def associer_pays_au_film(id_film: int, id_pays: int):
    associer_pays_film(id_film, id_pays)
    return {"message": f"Le pays (ID: {id_pays}) a bien été associé au film (ID: {id_film}) avec succès !"}


@app.delete("/films/{id_film}/pays/{id_pays}")
def supprimer_pays_du_film(id_film: int, id_pays: int):
    supprimer_pays_film(id_film, id_pays)
    return {"message": f"Le lien entre le film (ID: {id_film}) et le pays (ID: {id_pays}) a bien été supprimé."}


# TABLE LIEU_PRODUCTION : lieux et studios de tournage par film


@app.get("/lieux/film/{id_film}")
def lister_lieux_dun_film(id_film: int):
    recuperer = recuperer_lieux_du_film(id_film)
    return {"lieux": recuperer}


class LieuCreate(BaseModel):
    ville: str
    region: Optional[str] = None
    studio: Optional[str] = None
    id_film: int
    id_pays: int


@app.post("/lieux")
def ajouter_un_lieu_production(classe: LieuCreate):
    ajouter_lieu_production(
        ville=classe.ville,
        region=classe.region,
        studio=classe.studio,
        id_film=classe.id_film,
        id_pays=classe.id_pays,
    )
    return {"message": f"Le lieu de tournage à {classe.ville} a bien été créé"}


@app.delete("/lieu/{id_film}/{ville}/{studio}")
def supprimer_un_lieu_production(id_film: int, ville: str, studio: str):
    supprimer_lieu_production(id_film, ville, studio)
    return {"message": f"Le lieu de production du film (ID: {id_film}) a été supprimé avec succès"}


# TABLE UTILISATEUR : gestion des comptes et mots de passe


@app.get("/utilisateurs")
def lister_utilisateurs():
    recuperer = recuperer_utilisateurs()
    return {"utilisateurs": recuperer}


@app.get("/utilisateurs/{id_user}")
def recuperer_user_par_id(id_user: int):
    recuperer = recuperer_utilisateur_par_id(id_user)
    return {"utilisateur": recuperer}


class CreateUser(BaseModel):
    email: str
    nom: str
    mot_de_passe: str


@app.post("/utilisateurs")
def ajouter_user(classe: CreateUser):
    ajouter_utilisateur(
        nom=classe.nom,
        email=classe.email,
        mot_de_passe=classe.mot_de_passe,
    )
    return {"message": f"L'utilisateur portant le nom {classe.nom} a été ajouté avec succès"}


class MdpUpdate(BaseModel):
    mot_de_passe: str


@app.put("/utilisateurs/{id_user}")
def update_password(id_user: int, classe: MdpUpdate):
    modifier_mot_de_passe_utilisateur(
        id_user=id_user,
        nouveau_mot_de_passe=classe.mot_de_passe,
    )
    return {"message": f"Le mot de passe de l'utilisateur (ID: {id_user}) a été modifié avec succès"}


@app.delete("/utilisateurs/{id_user}")
def supprimer_un_utilisateur(id_user: int):
    supprimer_utilisateur(id_user)
    return {"message": f"L'utilisateur (ID: {id_user}) a été supprimé avec succès"}


# TABLE WATCHLIST : films à voir par utilisateur


@app.get("/utilisateurs/{id_user}/watchlist")
def recuperer_watchlist_user(id_user: int):
    recuperer = recuperer_watchlist_utilisateur(id_user)
    return {"id_user": id_user, "watchlist": recuperer}


@app.post("/utilisateurs/{id_user}/watchlist/{id_film}")
def ajouter_film_dans_watchlist(id_user: int, id_film: int):
    ajouter_film_watchlist(id_user=id_user, id_film=id_film)
    return {"message": f"Le film (ID: {id_film}) a bien été ajouté à la watchlist de l'utilisateur (ID: {id_user})."}


@app.delete("/utilisateurs/{id_user}/watchlist/{id_film}")
def supprimer_un_film_watchlist(id_user: int, id_film: int):
    supprimer_film_watchlist(id_user=id_user, id_film=id_film)
    return {"message": f"Le film (ID: {id_film}) a bien été retiré de la watchlist de l'utilisateur (ID: {id_user})."}


# TABLE LISTE_PERSO : listes créées par un utilisateur


@app.get("/utilisateurs/{id_user}/liste_perso")
def recuperer_listes_dun_utilisateur(id_user: int):
    recuperer = recuperer_listes_utilisateur(id_user)
    return {"id_user": id_user, "listes": recuperer}


class ListCreate(BaseModel):
    titre_liste: str
    description: Optional[str] = None
    visibilite: str = "prive"


@app.post("/utilisateurs/{id_user}/liste_perso")
def creer_une_liste_perso(id_user: int, classe: ListCreate):
    creer_liste_perso(
        id_user=id_user,
        titre_liste=classe.titre_liste,
        description=classe.description,
        visibilite=classe.visibilite,
    )
    return {"message": f"La liste personnelle '{classe.titre_liste}' a été créée avec succès"}


class ListUpdate(BaseModel):
    titre_liste: str
    description: Optional[str] = None
    visibilite: str = "prive"


@app.put("/liste_perso/{id_liste}")
def modifier_une_liste_perso(id_liste: int, classe: ListUpdate):
    modifier_liste_perso(
        id_liste=id_liste,
        titre_liste=classe.titre_liste,
        description=classe.description,
        visibilite=classe.visibilite,
    )
    return {"message": f"La liste (ID: {id_liste}) a été modifiée avec succès"}


@app.delete("/liste_perso/{id_liste}")
def supprimer_une_liste_perso(id_liste: int):
    supprimer_liste_perso(id_liste)
    return {"message": f"La liste (ID: {id_liste}) a bien été supprimée"}