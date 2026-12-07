from database import obtenir_connexion


#   TABLE : ACTEUR


# Retourne la liste résumée (id, nom, prénom) de tous les acteurs
def recuperer_acteurs():
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute("SELECT id_acteur, nom, prenom FROM ACTEUR")
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne les détails complets d'un acteur à partir de son identifiant (ou None s'il n'existe pas)
def recuperer_acteur_par_id(id_acteur):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id_acteur, nom, prenom, date_naissance, biographie, photo_url 
        FROM ACTEUR 
        WHERE id_acteur = ?
        """,
        (id_acteur,),
    )
    recuperer = curseur.fetchone()
    connexion.close()
    return recuperer


# Ajoute un nouvel acteur dans la table ACTEUR
def ajouter_acteur(nom, prenom, date_naissance, biographie, photo_url):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO ACTEUR (nom, prenom, date_naissance, biographie, photo_url)
        VALUES (?, ?, ?, ?, ?)
        """,
        (nom, prenom, date_naissance, biographie, photo_url),
    )

    connexion.commit()
    connexion.close()


# Met à jour les informations d'un acteur existant
def modifier_acteur(id_acteur, nom, prenom, date_naissance, biographie, photo_url):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE ACTEUR
        SET nom = ?, prenom = ?, date_naissance = ?, biographie = ?, photo_url = ?
        WHERE id_acteur = ?
        """,
        (nom, prenom, date_naissance, biographie, photo_url, id_acteur),
    )
    connexion.commit()
    connexion.close()


# Supprime un acteur selon son identifiant
def supprimer_acteur(id_acteur):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM ACTEUR WHERE id_acteur = ?
        """,
        (id_acteur,),
    )
    connexion.commit()
    connexion.close()


#   TABLE : FILMS


# Retourne la liste résumée (id, titre) de tous les films
def recuperer_films():
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute("SELECT id_film, titre_film FROM FILMS")
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne les informations complètes d'un film par son identifiant
def recuperer_film_par_id(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id_film, titre_film, realisateur, date_de_sortie, note, duree, budget
        FROM FILMS
        WHERE id_film = ?
        """,
        (id_film,),
    )
    recuperer = curseur.fetchone()
    connexion.close()
    return recuperer


# Ajoute un nouveau film dans la table FILMS
def ajouter_film(titre_film, realisateur, date_de_sortie, note, duree, budget):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO FILMS (titre_film, realisateur, date_de_sortie, note, duree, budget)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (titre_film, realisateur, date_de_sortie, note, duree, budget),
    )

    connexion.commit()
    connexion.close()


# Met à jour les informations d'un film existant
def modifier_film(id_film, titre_film, realisateur, date_de_sortie, note, duree, budget):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE FILMS
        SET titre_film = ?, realisateur = ?, date_de_sortie = ?, note = ?, duree = ?, budget = ?
        WHERE id_film = ?
        """,
        (titre_film, realisateur, date_de_sortie, note, duree, budget, id_film),
    )
    connexion.commit()
    connexion.close()


# Supprime un film selon son identifiant
def supprimer_film(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM FILMS WHERE id_film = ?
        """,
        (id_film,),
    )
    connexion.commit()
    connexion.close()


#    TABLE : GENRE


# Retourne tous les genres (id, nom)
def recuperer_genre():
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute("SELECT id_genre, nom_genre FROM GENRE")
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne un genre selon son identifiant
def recuperer_genre_par_id(id_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id_genre, nom_genre FROM GENRE
        WHERE id_genre = ?
        """,
        (id_genre,),
    )
    recuperer = curseur.fetchone()
    connexion.close()
    return recuperer


# Ajoute un genre en ignorant les doublons éventuels sur nom_genre
def ajouter_genre(nom_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT OR IGNORE INTO GENRE (nom_genre)
        VALUES (?)
        """,
        (nom_genre,),
    )
    connexion.commit()
    connexion.close()


# Modifie le nom d'un genre existant
def modifier_genre(id_genre, nom_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE GENRE
        SET nom_genre = ?
        WHERE id_genre = ?
        """,
        (nom_genre, id_genre,),
    )
    connexion.commit()
    connexion.close()


# Supprime un genre selon son identifiant
def supprimer_genre(id_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM GENRE
        WHERE id_genre = ?
        """,
        (id_genre,),
    )
    connexion.commit()
    connexion.close()


#   TABLE DE LIAISON : FILM_GENRE


# Lie un film à un genre (ignore si l'association existe déjà)
def associer_genre_film(id_film, id_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT OR IGNORE INTO FILM_GENRE (id_film, id_genre) 
        VALUES (?, ?)
        """,
        (id_film, id_genre),
    )

    connexion.commit()
    connexion.close()


# Retourne tous les genres associés à un film donné
def recuperer_genres_du_film(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT GENRE.id_genre, GENRE.nom_genre 
        FROM GENRE
        JOIN FILM_GENRE ON GENRE.id_genre = FILM_GENRE.id_genre
        WHERE FILM_GENRE.id_film = ?
        """,
        (id_film,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Retourne tous les films associés à un genre donné
def recuperer_films_par_genre(id_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT FILMS.id_film, FILMS.titre_film, FILMS.realisateur, FILMS.date_de_sortie, FILMS.note 
        FROM FILMS
        JOIN FILM_GENRE ON FILMS.id_film = FILM_GENRE.id_film
        WHERE FILM_GENRE.id_genre = ?
        """,
        (id_genre,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Retire l'association entre un film et un genre
def supprimer_genre_film(id_film, id_genre):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM FILM_GENRE 
        WHERE id_film = ? AND id_genre = ?
        """,
        (id_film, id_genre),
    )

    connexion.commit()
    connexion.close()


#   TABLE DE LIAISON : CASTING


# Ajoute un acteur au casting d'un film avec son nom de personnage
def associer_acteur_film(id_film, id_acteur, nom_personnage):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT OR IGNORE INTO CASTING (id_film, id_acteur, nom_personnage)
        VALUES(?, ?, ?)
        """,
        (id_film, id_acteur, nom_personnage),
    )
    connexion.commit()
    connexion.close()


# Retourne le casting d'un film (nom, prénom de l'acteur et nom du personnage)
def recuperer_casting_film(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT ACTEUR.nom, ACTEUR.prenom, CASTING.nom_personnage 
        FROM CASTING
        JOIN ACTEUR ON ACTEUR.id_acteur = CASTING.id_acteur
        WHERE CASTING.id_film = ?
        """,
        (id_film,),
    )
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne les films dans lesquels un acteur donné a joué
def recuperer_films_de_acteur(id_acteur):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT FILMS.id_film, FILMS.titre_film, FILMS.realisateur, FILMS.date_de_sortie, FILMS.note 
        FROM FILMS
        JOIN CASTING ON CASTING.id_film = FILMS.id_film
        WHERE CASTING.id_acteur = ?
        """,
        (id_acteur,),
    )
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Modifie le nom du personnage d'un acteur dans un film donné
def modifier_nom_personnage(id_film, id_acteur, nouveau_nom_personnage):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE CASTING
        SET nom_personnage = ?
        WHERE id_film = ? AND id_acteur = ?
        """,
        (nouveau_nom_personnage, id_film, id_acteur),
    )
    connexion.commit()
    connexion.close()


# Retire un acteur du casting d'un film
def supprimer_acteur_casting(id_film, id_acteur):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM CASTING
        WHERE id_film = ? AND id_acteur = ?
        """,
        (id_film, id_acteur),
    )

    connexion.commit()
    connexion.close()


#    TABLE : PAYS


# Retourne la liste (id, nom) de tous les pays
def recuperer_pays():
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute("SELECT id_pays, nom FROM PAYS")
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne les informations complètes d'un pays selon son identifiant
def recuperer_pays_par_id(id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id_pays, nom, code_ISO, annee_debut, annee_fin, existe FROM PAYS
        WHERE id_pays = ?
        """,
        (id_pays,),
    )
    recuperer = curseur.fetchone()
    connexion.close()
    return recuperer


# Ajoute un pays dans la table PAYS
def ajouter_pays(nom, code_ISO, annee_debut, annee_fin, existe):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO PAYS (nom, code_ISO, annee_debut, annee_fin, existe)
        VALUES (?, ?, ?, ?, ?)
        """,
        (nom, code_ISO, annee_debut, annee_fin, existe),
    )

    connexion.commit()
    connexion.close()


# Supprime un pays selon son identifiant
def supprimer_pays(id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM PAYS
        WHERE id_pays = ?
        """,
        (id_pays,),
    )

    connexion.commit()
    connexion.close()


# TABLE DE LIAISON : FILM_PAYS_PRODUCTION


# Associe un film à un pays de production (ignore si déjà lié)
def associer_pays_film(id_film, id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT OR IGNORE INTO FILM_PAYS_PRODUCTION (id_film, id_pays) 
        VALUES (?, ?)
        """,
        (id_film, id_pays),
    )

    connexion.commit()
    connexion.close()


# Retourne les pays de production associés à un film
def recuperer_pays_du_film(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT PAYS.id_pays, PAYS.nom, PAYS.code_ISO 
        FROM PAYS
        JOIN FILM_PAYS_PRODUCTION ON PAYS.id_pays = FILM_PAYS_PRODUCTION.id_pays
        WHERE FILM_PAYS_PRODUCTION.id_film = ?
        """,
        (id_film,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Retourne les films rattachés à un pays de production donné
def recuperer_films_par_pays(id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT FILMS.id_film, FILMS.titre_film, FILMS.realisateur, FILMS.date_de_sortie, FILMS.note 
        FROM FILMS
        JOIN FILM_PAYS_PRODUCTION ON FILMS.id_film = FILM_PAYS_PRODUCTION.id_film
        WHERE FILM_PAYS_PRODUCTION.id_pays = ?
        """,
        (id_pays,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Retire l'association entre un film et un pays de production
def supprimer_pays_film(id_film, id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM FILM_PAYS_PRODUCTION 
        WHERE id_film = ? AND id_pays = ?
        """,
        (id_film, id_pays),
    )

    connexion.commit()
    connexion.close()


#   TABLE : LIEU_PRODUCTION


# Ajoute un lieu/studio de tournage rattaché à un film et un pays
def ajouter_lieu_production(ville, region, studio, id_film, id_pays):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO LIEU_PRODUCTION (ville, region, studio, id_film, id_pays)
        VALUES (?, ?, ?, ?, ?)
        """,
        (ville, region, studio, id_film, id_pays),
    )

    connexion.commit()
    connexion.close()


# Retourne les lieux de production d'un film avec le nom du pays (LEFT JOIN si id_pays est NULL)
def recuperer_lieux_du_film(id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT LIEU_PRODUCTION.ville, LIEU_PRODUCTION.region, LIEU_PRODUCTION.studio, PAYS.nom AS nom_pays
        FROM LIEU_PRODUCTION
        LEFT JOIN PAYS ON LIEU_PRODUCTION.id_pays = PAYS.id_pays
        WHERE LIEU_PRODUCTION.id_film = ?
        """,
        (id_film,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Supprime un lieu de production correspondant au film, à la ville et au studio
def supprimer_lieu_production(id_film, ville, studio):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM LIEU_PRODUCTION 
        WHERE id_film = ? AND ville = ? AND studio = ?
        """,
        (id_film, ville, studio),
    )

    connexion.commit()
    connexion.close()


#  TABLE : UTILISATEUR


# Retourne la liste résumée (id, nom, email) des utilisateurs
def recuperer_utilisateurs():
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute("SELECT id_user, nom, email FROM UTILISATEUR")
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


# Retourne les informations d'un utilisateur selon son identifiant
def recuperer_utilisateur_par_id(id_user):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id_user, email, nom, mot_de_passe FROM UTILISATEUR
        WHERE id_user = ?
        """,
        (id_user,),
    )
    recuperer = curseur.fetchone()
    connexion.close()
    return recuperer


# Crée un nouvel utilisateur
def ajouter_utilisateur(email, nom, mot_de_passe):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO UTILISATEUR (email, nom, mot_de_passe)
        VALUES (?, ?, ?)
        """,
        (email, nom, mot_de_passe),
    )

    connexion.commit()
    connexion.close()


# Met à jour le mot de passe d'un utilisateur
def modifier_mot_de_passe_utilisateur(id_user, nouveau_mot_de_passe):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE UTILISATEUR
        SET mot_de_passe = ?
        WHERE id_user = ?
        """,
        (nouveau_mot_de_passe, id_user),
    )
    connexion.commit()
    connexion.close()


# Supprime un utilisateur selon son identifiant
def supprimer_utilisateur(id_user):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM UTILISATEUR WHERE id_user = ?
        """,
        (id_user,),
    )
    connexion.commit()
    connexion.close()


# TABLE DE LIAISON : WATCHLIST


# Ajoute un film à la watchlist d'un utilisateur (ignore si déjà présent)
def ajouter_film_watchlist(id_user, id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT OR IGNORE INTO WATCHLIST (id_user, id_film)
        VALUES (?, ?)
        """,
        (id_user, id_film),
    )
    connexion.commit()
    connexion.close()


# Retire un film de la watchlist d'un utilisateur
def supprimer_film_watchlist(id_user, id_film):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM WATCHLIST
        WHERE id_user = ? AND id_film = ?
        """,
        (id_user, id_film),
    )
    connexion.commit()
    connexion.close()


# Retourne tous les films présents dans la watchlist d'un utilisateur
def recuperer_watchlist_utilisateur(id_user):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT FILMS.id_film, FILMS.titre_film, FILMS.realisateur, FILMS.date_de_sortie, FILMS.note 
        FROM FILMS
        JOIN WATCHLIST ON FILMS.id_film = WATCHLIST.id_film
        WHERE WATCHLIST.id_user = ?
        """,
        (id_user,),
    )
    recuperer = curseur.fetchall()
    connexion.close()
    return recuperer


#  TABLE : LISTE_PERSO


# Crée une liste personnalisée pour un utilisateur (privée par défaut)
def creer_liste_perso(id_user, titre_liste, description=None, visibilite="prive"):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        INSERT INTO LISTE_PERSO (id_user, titre_liste, description, visibilite)
        VALUES (?, ?, ?, ?)
        """,
        (id_user, titre_liste, description, visibilite),
    )

    connexion.commit()
    connexion.close()


# Retourne toutes les listes personnalisées d'un utilisateur
def recuperer_listes_utilisateur(id_user):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        SELECT id, titre_liste, description, visibilite 
        FROM LISTE_PERSO 
        WHERE id_user = ?
        """,
        (id_user,),
    )

    resultat = curseur.fetchall()
    connexion.close()
    return resultat


# Supprime une liste personnalisée selon son identifiant
def supprimer_liste_perso(id_liste):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        DELETE FROM LISTE_PERSO 
        WHERE id = ?
        """,
        (id_liste,),
    )

    connexion.commit()
    connexion.close()


# Modifie le titre, la description et la visibilité d'une liste personnalisée
def modifier_liste_perso(id_liste, titre_liste, description, visibilite):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()

    curseur.execute(
        """
        UPDATE LISTE_PERSO
        SET titre_liste = ?, description = ?, visibilite = ?
        WHERE id = ?
        """,
        (titre_liste, description, visibilite, id_liste),
    )
    connexion.commit()
    connexion.close()