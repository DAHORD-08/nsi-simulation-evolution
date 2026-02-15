# Créé par Sacha, le 13/02/2026 en Python 3.7

from tileClass import*
from time import*
from random import*
from math import*

def ajouter_champ(tile): # Ajoute un champs autour d'une case uniquement sur un case de foret

    tiles_en_croix = tile.get_tiles_objects_en_croix()
    random = randint(0,3)
    random_tile = tiles_en_croix[random]
    while random_tile.get_type() != 'Foret':
        random = randint(0,3)
        random_tile = tiles_en_croix[random]
    random_tile.change_type('Champs')

def ajouter_ville(tile): # Ajoute une ville autour d'une case uniquement sur un case de foret

    tiles_en_croix = tile.get_tiles_objects_en_croix()
    random = randint(0,3)
    random_tile = tiles_en_croix[random]
    un_champs_autour = False
    une_foret_autour = False

    for t in tiles_en_croix: # on verif si il y a bien un champs ou une foret pour etendre la ville autour
        if t.get_type() == 'Foret':
            une_foret_autour = True
        if t.get_type() == 'Champs':
            un_champs_autour = True

    if une_foret_autour:
        while random_tile.get_type() != 'Foret':
            random = randint(0,3)
            random_tile = tiles_en_croix[random]
        random_tile.change_type('Ville')

    else:
        if un_champs_autour:
            while random_tile.get_type() != 'Champs':
                random = randint(0,3)
                random_tile = tiles_en_croix[random]

            random_tile.change_type('Ville')

def analyse_richesse_du_sol(tile):
    indice_richesse = 0
    tile_autour = tile.get_tiles_objects_arround()
    if tile.get_type() == 'Ville':
        indice_richesse = 8
    if tile.get_type() == 'Champs':
        indice_richesse = 8.5
    if tile.get_type() == 'Foret' or tile.get_type() == 'Lac':
        indice_richesse = 9

    for tile in tile_autour:
        if tile.get_type() == 'Champs':
            indice_richesse -= 0.5
        if tile.get_type() == 'Ville':
            indice_richesse -= 1
    return str(round(indice_richesse / 9 * 100,1)) + '%'

# Fonction De Saël =============================================================

def population_Ville_Total(tile):

    tps = []               # Liste des tuiles déjà prise en compte
    population_totale = 0
    ville = [tile]         # Tuiles à voir
    tps.append(tile)

    while not ville == []: # tant que la liste liste n'est pas vide, ça ne s'arrete pas

        tuile = ville.pop(0)

        if tuile.type=='Ville':
            population_totale += tuile.get_i_demo()           # on additionne l'indice domographique de chaque  ville
            liste_voisin = tuile.get_tiles_objects_en_croix() # on cherche tout les voisin en haut, en bas, a droite, a gauche de notre ville

            for voisin in liste_voisin:
                if voisin is not None and voisin not in tps:  # on regarde si il y a bien un voisin et si il est pas deja  ranger dans notre liste  tps
                    tps.append(voisin)
                    ville.append(voisin)

    return population_totale # on renvoi notre totale

