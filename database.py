import sqlite3

connexion = sqlite3.connect("cinebase")
connexion.execute("PRAGMA foreign_keys = ON;")  # Pour les contraintes de cle étrangère

curseur = connexion.cursor()

# Stocke les films, unicité sur le couple titre/réalisateur
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS FILMS(
    id_film INTEGER PRIMARY KEY AUTOINCREMENT,
    titre_film TEXT NOT NULL,
    realisateur TEXT NOT NULL,
    date_de_sortie INT NOT NULL,
    note INT,
    duree INT,
    budget INT,
    UNIQUE (titre_film, realisateur));
    """
)

# Stocke les genres cinématographiques disponibles avec nom unique
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS GENRE(
    id_genre INTEGER PRIMARY KEY AUTOINCREMENT,
    nom_genre TEXT NOT NULL UNIQUE);
    """
)

# Associe un ou plusieurs genres à un film
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS FILM_GENRE(
    id_film INT,
    id_genre INT,
    FOREIGN KEY(id_film) REFERENCES FILMS(id_film),
    FOREIGN KEY(id_genre) REFERENCES GENRE(id_genre),
    PRIMARY KEY (id_film, id_genre));
    """
)

# Stocke les informations des acteurs
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS ACTEUR(
    id_acteur INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    date_naissance TEXT,
    biographie TEXT,
    photo_url TEXT);
    """
)

# Associe les acteurs aux films et précise le rôle/personnage joué
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS CASTING(
    id_film INT,
    id_acteur INT,
    nom_personnage TEXT,
    FOREIGN KEY(id_film) REFERENCES FILMS(id_film),
    FOREIGN KEY(id_acteur) REFERENCES ACTEUR(id_acteur),
    PRIMARY KEY (id_film, id_acteur));
    """
)

# Stocke les pays (avec période d'existence et statut actif par défaut)
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS PAYS(
    id_pays INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    code_ISO TEXT NOT NULL,
    annee_debut INT,
    annee_fin INT,
    existe BOOLEAN NOT NULL DEFAULT 1);
    """
)

# Associe un film à son ou ses pays de production
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS FILM_PAYS_PRODUCTION(
    id_film INT,
    id_pays INT,
    FOREIGN KEY(id_film) REFERENCES FILMS(id_film),
    FOREIGN KEY(id_pays) REFERENCES PAYS(id_pays),
    PRIMARY KEY (id_film, id_pays));
    """
)

# Stocke les lieux et studios de tournage rattachés à un film et un pays
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS LIEU_PRODUCTION(
    ville TEXT,
    region TEXT,
    studio TEXT,
    id_film INT,
    id_pays INT,
    FOREIGN KEY(id_film) REFERENCES FILMS(id_film),
    FOREIGN KEY(id_pays) REFERENCES PAYS(id_pays));
    """
)

# Stocke les comptes utilisateurs (email unique)
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS UTILISATEUR(
    id_user INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    nom TEXT NOT NULL,
    mot_de_passe TEXT NOT NULL);
    """
)

# Stocke les films mis en watchlist par chaque utilisateur
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS WATCHLIST(
    id_user INT,
    id_film INT,
    FOREIGN KEY(id_user) REFERENCES UTILISATEUR(id_user),
    FOREIGN KEY(id_film) REFERENCES FILMS(id_film),
    PRIMARY KEY (id_user, id_film));
    """
)

# Stocke les listes personnalisées créées par un utilisateur (avec visibilité privée par défaut et titre unique par user)
curseur.execute(
    """
    CREATE TABLE IF NOT EXISTS LISTE_PERSO(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titre_liste TEXT NOT NULL,
    description TEXT,
    visibilite TEXT NOT NULL DEFAULT 'prive',
    id_user INT,
    CHECK (visibilite IN('prive','non_repertorie','public')),
    FOREIGN KEY(id_user) REFERENCES UTILISATEUR(id_user),
    UNIQUE(id_user,titre_liste));
    """
)


# Ouvre une nouvelle connexion avec les clés étrangères activées pour chaque requête
def obtenir_connexion():
    connexion_locale = sqlite3.connect("cinebase")
    connexion_locale.execute("PRAGMA foreign_keys = ON;")
    return connexion_locale


connexion.commit()
connexion.close()