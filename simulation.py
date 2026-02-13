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
    while random_tile.get_type() != 'Foret':
        random = randint(0,3)
        random_tile = tiles_en_croix[random]
    random_tile.change_type('Ville')

def analyse_richesse_du_sol(tile):

    tile_autour = tile.get_tiles_objects_arround()
    if tile.get_type() == 'Ville':
        indice_richesse = 8
    if tile.get_type() == 'Champs':
        indice_richesse = 8.5
    if tile.get_type() == 'Foret':
        indice_richesse = 9

    for tile in tile_autour:
        if tile.get_type() == 'Champs':
            indice_richesse -= 0.5
        if tile.get_type() == 'Ville':
            indice_richesse -= 1
    return str(round(indice_richesse / 9 * 100,1)) + '%'

print(t1.get_tiles_objects_arround())
ajouter_champ(t1)
print(t1.get_tiles_objects_arround())
ajouter_ville(t1)
print(t1.get_tiles_objects_arround())
print(analyse_richesse_du_sol(t1))
