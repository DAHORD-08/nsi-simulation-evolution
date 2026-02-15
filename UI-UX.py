import pygame
import sys
from tileClass import *
from simulation import *
from random import *

def etendre_grille(grille, extension): # permet d'automatiquement agrandir la zone de tiles
    existantes = {t.get_xy() for t in grille}

    for y in range(-1-extension, 2+extension):
        for x in range(-1-extension, 2+extension):
            if (x, y) not in existantes:
                type_tile = ('Foret','Foret','Foret','Foret','Foret','Foret','Foret','Foret','Foret','Lac')[randint(0,9)]
                grille.append(Tile(type_tile, (x, y)))

def fermer_map(grille, extension):
    existantes = {t.get_xy() for t in grille}

    for y in range(-1-extension, 2+extension):
        for x in range(-1-extension, 2+extension):
            if (x, y) not in existantes:
                type_tile = 'Lac'
                grille.append(Tile(type_tile, (x, y)))

etendre_grille(tile_map_objects,3) # 0 = Zone de 3x3 / 1 = 5x5 etc...
fermer_map(tile_map_objects,4) # +1 par rapport a entendre_grille pour fermer la map avec de l'eau

# Initialisation de Pygame
pygame.init()

# --- CONSTANTES ---
# Dimensions de la fenêtre
LARGEUR_FENETRE = 1200
HAUTEUR_FENETRE = 1000
TAILLE_TUILE = 60

# Couleurs (format RGB)
COULEUR_FOND = (30, 30, 30)         # Gris
COULEUR_TEXTE = (0, 0, 0)           # Noir
COULEUR_BORDURE = (0, 0, 0)         # Noir
COULEUR_SURVOL = (255, 255, 255)    # Blanc
COULEUR_BOUTON = (70, 130, 180)     # Bleu
COULEUR_TEXTE_UI = (255, 255, 255)  # Blanc

# Couleurs pour chaque type de tuile
COULEURS_TUILES = {
    "Ville": (169, 169, 169),    # Gris
    "Foret": (34, 139, 34),      # Vert
    "Champs": (255, 215, 0),     # Jaune
    "Rien": (245, 245, 245),     # Blanc
    'Lac': (54, 176, 201)        # Bleu
}


# --- FONCTIONS ---

def calculer_position(tuile, centre_x, centre_y):

    x, y = tuile.get_xy()
    pos_x = centre_x + (x * TAILLE_TUILE) - (TAILLE_TUILE // 2)
    pos_y = centre_y - (y * TAILLE_TUILE) - (TAILLE_TUILE // 2)
    return pos_x, pos_y


def trouver_tuile_sous_souris(position_souris, centre_x, centre_y):

    for tuile in tile_map_objects:
        pos_x, pos_y = calculer_position(tuile, centre_x, centre_y)
        zone = pygame.Rect(pos_x, pos_y, TAILLE_TUILE, TAILLE_TUILE)

        if zone.collidepoint(position_souris):
            return tuile

    return None


def calculer_richesse(tuile):

    voisins = tuile.get_tiles_objects_arround()

    # Si des voisins manquent (tuile au bord)
    if None in voisins:
        return "N/A"

    # Sinon utiliser la fonction de simulation.py
    return analyse_richesse_du_sol(tuile)

# Regles d'evolution ICI ==================================================================================

def faire_evoluer():

    nb_villes = 0
    nb_champs = 0

    # Pour chaque tuile de la carte
    for tuile in tile_map_objects:
        # On ignore les tuiles au bord
        if None in tuile.get_tiles_objects_arround():
            continue # passe à la tuile suivante si une tuile autour est manquante (bord de la grille)

        # On vérifie qu'il y a des Forêts autour
        tuiles_autour = tuile.get_tiles_objects_en_croix()
        if None in tuiles_autour:
            continue # passe à la tuile suivante si une tuile en croix est manquante (bord de la grille)

        # Y a-t-il au moins une Forêt ?
        a_des_forets = False
        for t in tuiles_autour:
            if t is not None and t.get_type() == 'Foret':
                a_des_forets = True
                break # sort de la boucle dès qu'on trouve une Forêt

        if not a_des_forets:
            continue # passe à la tuile suivante si aucune Forêt n'est trouvée

        # Calculer la richesse
        richesse_texte = analyse_richesse_du_sol(tuile)
        richesse = float(richesse_texte.replace('%', ''))
        population = tuile.get_i_demo()

        # Appliquer les règles d'évolution

        if tuile.get_type() == 'Ville' and population == 1000:
            ville_autour = False
            ville_autour_deja_pleine = False
            for t in tuiles_autour:
                if t.get_type() == 'Ville':
                    ville_autour = True
                    if t.get_i_demo() == 1000:
                        ville_autour_deja_pleine = True
            if ville_autour == False or ville_autour_deja_pleine == True:
                if nb_villes == 0:
                    ajouter_ville(tuile)
                    nb_villes += 1


        elif tuile.get_type() == 'Ville' and population < 500:
            champs_autour = False
            for t in tuiles_autour:
                if t.get_type() == 'Champs':
                    champs_autour = True
            if champs_autour == True:
                tuile.update_i_demo(100)

            else:
                ajouter_champ(tuile)
                nb_champs += 1
                tuile.update_i_demo(100)

        elif tuile.get_type() == 'Ville' and population >= 500 and population <= 1000:
            champs_autour = 0
            for t in tuiles_autour:
                if t.get_type() == 'Champs':
                    champs_autour += 1
            if champs_autour >= 2:
                tuile.update_i_demo(100)

            else:
                ajouter_champ(tuile)
                nb_champs += 1
                tuile.update_i_demo(100)

# ====================================================================================================


    # Créer le message de résultat
    if nb_villes > 0 or nb_champs > 0:
        ajouts = []
        if nb_villes > 0:
            ajouts.append(f"{nb_villes} Ville(s)")
        if nb_champs > 0:
            ajouts.append(f"{nb_champs} Champs")
        return f"Tour terminé : {' + '.join(ajouts)} ajouté(s)"
    else:
        return "Tour terminé : aucune expansion possible"


def afficher_tuile(ecran, tuile, centre_x, centre_y, est_survolee, police):

    # Calculer où dessiner
    pos_x, pos_y = calculer_position(tuile, centre_x, centre_y)
    type_tuile = tuile.get_type()

    # Créer le rectangle
    couleur = COULEURS_TUILES.get(type_tuile, (255, 0, 255))
    zone = pygame.Rect(pos_x, pos_y, TAILLE_TUILE, TAILLE_TUILE)

    # Dessiner le rectangle
    pygame.draw.rect(ecran, couleur, zone)

    # Dessiner la bordure
    if est_survolee:
        pygame.draw.rect(ecran, COULEUR_SURVOL, zone, 5)
    else:
        pygame.draw.rect(ecran, COULEUR_BORDURE, zone, 3)

    # Écrire le type au centre d'une tuile
    texte = police.render(type_tuile, True, COULEUR_TEXTE)
    zone_texte = texte.get_rect(center=zone.center)
    ecran.blit(texte, zone_texte)


def afficher_interface(ecran, message, zone_bouton, police, texte_bouton):

    # Message d'infos
    texte_message = police.render(message, True, COULEUR_TEXTE_UI)
    ecran.blit(texte_message, (20, 20))

    # Bouton "Tour Suivant"
    pygame.draw.rect(ecran, COULEUR_BOUTON, zone_bouton)
    ecran.blit(texte_bouton, (zone_bouton.x + 10, zone_bouton.y + 5))


# --- PROGRAMME PRINCIPAL ---

def main():

    # Créer la fenêtre
    ecran = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE))
    pygame.display.set_caption("Simulation Evolution - Grille 3x3")

    # Créer les polices
    police_tuile = pygame.font.SysFont('Arial', 20, bold=True)
    police_interface = pygame.font.SysFont('Arial', 24)

    # Créer le bouton "Tour Suivant"
    zone_bouton = pygame.Rect(LARGEUR_FENETRE - 180, 10, 160, 40)
    texte_bouton = police_interface.render("Tour Suivant", True, COULEUR_TEXTE_UI)

    programme_actif = True
    message = "Survolez une tuile pour voir sa richesse du sol"

    # Calculer le centre de l'écran
    centre_x = LARGEUR_FENETRE // 2
    centre_y = HAUTEUR_FENETRE // 2

    # --- BOUCLE PRINCIPALE ---
    while programme_actif:
        # Où est la souris ?
        position_souris = pygame.mouse.get_pos()
        tuile_survolee = trouver_tuile_sous_souris(position_souris, centre_x, centre_y)

        # Gérer les événements
        for evenement in pygame.event.get():
            # Fermer la fenêtre
            if evenement.type == pygame.QUIT:
                programme_actif = False

            # Clic de souris
            if evenement.type == pygame.MOUSEBUTTONDOWN:
                if evenement.button == 1:  # Clic gauche
                    # A-t-on cliqué sur le bouton ?
                    if zone_bouton.collidepoint(position_souris):
                        message = faire_evoluer()

        # Si on survole une tuile, on affiche ses infos
        if tuile_survolee and tuile_survolee.get_type() == 'Ville':
            richesse = calculer_richesse(tuile_survolee)
            type_tuile = tuile_survolee.get_type()
            i_demo = tuile_survolee.get_i_demo()
            population_totale = population_Ville_Total(tuile_survolee)

            message = f"Type: {type_tuile} | Richesse du sol: {richesse} | Population case: {i_demo} | Population totale: {population_totale}"
        else:
            if tuile_survolee:
                richesse = calculer_richesse(tuile_survolee)
                type_tuile = tuile_survolee.get_type()
                message = f"Type: {type_tuile} | Richesse du sol: {richesse}"


        # --- AFFICHAGE ---
        # fond d'écran
        ecran.fill(COULEUR_FOND)

        # Dessiner l'interface (message + bouton)
        afficher_interface(ecran, message, zone_bouton, police_interface, texte_bouton)

        # Dessiner toutes les tuiles
        for tuile in tile_map_objects:
            est_survolee = (tuile == tuile_survolee)
            afficher_tuile(ecran, tuile, centre_x, centre_y, est_survolee, police_tuile)

        # Rafraîchir l'écran
        pygame.display.flip()

    # Quitter Pygame
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()