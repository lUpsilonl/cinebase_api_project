import sqlite3
connexion = sqlite3.connect("cinebase") #connexion à la base de donnée cinebase
connexion.execute("PRAGMA foreign_keys = ON;")  # sécurité pour les clés étrangères
curseur = connexion.cursor()  #permet de transiter les requêtes SQL depuis python vers bd

#liste des differents films avec leur valeur pour chaque colonne
films = [
    ("Mais où est donc passée la 7e compagnie ?","Robert Lamoureux",1973,7,91,3000000,),
    ("Le Grand Restaurant", "Jacques Besnard", 1966, 7, 85, 2500000),
    ("Full Metal Jacket", "Stanley Kubrick", 1987, 8, 116, 30000000),
]

#INSERT OR IGNORE sert à éviter un plantage ou des doublons si la ligne existe déjà
#.executemany() permet d'executer la même requête en une seule fois avec dans ce cas, plusieurs films ce qui nous évite d'effectuer 3 .execute() séparés.
#.executemany() permet également d'intégrer les points d'interrogation, qui permettent de ne jamais executer le contenu des variables comme du code SQL, et ainsi se protéger des injections SQL

#On ajoute différents films dans la table FILMS
curseur.executemany(
    """
    INSERT OR IGNORE INTO FILMS (titre_film, realisateur, date_de_sortie, note, duree, budget) 
    VALUES (?, ?, ?, ?, ?, ?);
    """,
    films,
)


genres = [
    ("Comédie",),
    ("Guerre",),
    ("Drame",),
]

#On ajoute différents genres de films dans la table GENRE
curseur.executemany(
    """
    INSERT OR IGNORE INTO GENRE (nom_genre) 
    VALUES (?);
    """,
    genres,
)

utilisateurs = [
    ("isthatyoujohnwayne@gmail.com", "anyone", "Qhrekh!sj1R"),
    ("isthisme@gmail.com", "anyone2", "KSJ34xRw4*aK!"),
]

#On ajoute deux utilisateurs et leurs informations personnelles
curseur.executemany(
    """
    INSERT OR IGNORE INTO UTILISATEUR (email, nom, mot_de_passe) 
    VALUES (?, ?, ?);
    """,
    utilisateurs,
)

#On associe deux genres pour un même film (full metal jacket étant l'id 3), en plus des deux autres films
film_genres = [
    (1,1),
    (2,1),
    (3,2),
    (3,3),
]

curseur.executemany(
    """
    INSERT OR IGNORE INTO FILM_GENRE (id_film, id_genre) 
    VALUES (?, ?);
    """,
    film_genres,
)


acteurs = [
    ("Jean","Lefebvre","19-03-1926","Acteur de la 7e compagnie.","https://example.com/tassin.jpg",),
    ("Louis","de Funès","31-07-1914","Légende du cinéma comique français.","https://example.com/funes.jpg",),
    ("Lee","Ermey","24-03-1944","Célèbre sergent instructeur dans Full Metal Jacket.","https://example.com/ermey.jpg",),
]
#Ajout d'acteurs issus de chaque film depuis la liste
curseur.executemany(
    """
    INSERT OR IGNORE INTO ACTEUR (nom, prenom, date_naissance, biographie, photo_url) 
    VALUES (?, ?, ?, ?, ?);
    """,
    acteurs,
)

#Création des pays en adéquation avec les films
#None représente la date de fin, aucune pour ces deux pays
#La date de fin est importante pour les pays disparus tel que l'URSS, la Tchécoslovaquie etc. Ainsi, nous savons si un film a été produit dans le pays actuel ou bien celui qui n'existe plus
# exemple pour l'URSS : ("Union soviétique", "SU", 1922, 1991, 0)
pays = [
    ("France", "FR", 1789, None, 1),
    ("États-Unis", "US", 1776, None, 1),
    ("Royaume-Uni", "GB", 1801, None, 1),
]
curseur.executemany(
    """
    INSERT OR IGNORE INTO PAYS (nom, code_ISO, annee_debut, annee_fin, existe) 
    VALUES (?, ?, ?, ?, ?);
    """,
    pays,
)


casting = [
    (1,1,'Tassin'),
    (2, 2, "Septime"),
    (3,3,"Sergent Hartman",),
]
#ajout des differents acteurs dans le casting de chaque film
curseur.executemany(
    """
    INSERT OR IGNORE INTO CASTING (id_film, id_acteur, nom_personnage) 
    VALUES (?, ?, ?);
    """,
    casting,
)


film_pays = [
    (1, 1),
    (2, 1),
    (3, 2),
]

#On associe chaque film à son pays de production
curseur.executemany(
    """
    INSERT OR IGNORE INTO FILM_PAYS_PRODUCTION (id_film, id_pays) 
    VALUES (?, ?);
    """,
    film_pays,
)


lieux_prod = [
    ("Boulogne-Billancourt", "Île-de-France", "Studios de Billancourt", 1, 1),
    ("Nice", "Provence-Alpes-Côte d'Azur", "Studios de la Victorine", 2, 1),
    ("Iver Heath", "Buckinghamshire", "Pinewood Studios", 3, 3),
]

#ajout des lieux de productions de chaque film
curseur.executemany(
    """
    INSERT OR IGNORE INTO LIEU_PRODUCTION (ville, region, studio, id_film, id_pays) 
    VALUES (?, ?, ?, ?, ?);
    """,
    lieux_prod,
)


watchlist = [
    (1, 3),
    (2, 1),
]
#ajout des films en watchlist pour chaque utilisateur
curseur.executemany(
    """
    INSERT OR IGNORE INTO WATCHLIST (id_user, id_film) 
    VALUES (?, ?);
    """,
    watchlist,
)

listes_perso = [
    ("Favoris", None, "public", 1),
    ("Films de guerre", None, "prive", 2),
]
#ajout de listes perso pour chaque utilisateur
curseur.executemany(
    """
    INSERT OR IGNORE INTO LISTE_PERSO (titre_liste, description, visibilite, id_user) 
    VALUES (?, ?, ?, ?);
    """,
    listes_perso,
)


connexion.commit() #sauvgarde des modifications
connexion.close() #rompt la connexion

print("Base de données alimentée, OK")