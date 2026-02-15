# Créé par saeld, le 15/02/2026 en Python 3.7
from tileClass import*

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


t3.change_type("Ville")
t4.change_type("Ville")
t1.set_i_demo(500)

t3.set_i_demo(500)
t4.set_i_demo(500)

t10 = Tile('Ville',(0,2))
t10.set_i_demo(500)
tile_map_objects.append(t10)

print(f"La population totale de la ville est de {population_Ville_Total(t1)} habitants")