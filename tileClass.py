# Class de Sacha

class Tile:

    def __init__(self,type,xy): # type(str) : (Ville,Foret,Champs...) / xy(tuple) : (x,y)
        self.type = type
        self.xy = xy

    def __str__(self):
        return str(self.type) + ' / ' + str(self.xy)

    def get_xy(self): # renvoie coordonnées de la tuile (tuple)
        return self.xy

    def get_tiles_arround(self): # renvoie les coordonnées de toutes les tuiles autour, tuple de tuples :

        ''' Indices Tuples autours :

                    0 1 2
                    3 X 4
                    5 6 7
        '''
        return ((self.xy[0] - 1,self.xy[1] + 1),(self.xy[0],self.xy[1] + 1),(self.xy[0] + 1,self.xy[1] + 1),(self.xy[0] - 1,self.xy[1]),(self.xy[0] + 1,self.xy[1]),(self.xy[0] - 1,self.xy[1] - 1),(self.xy[0],self.xy[1] - 1),(self.xy[0] + 1,self.xy[1] - 1))

    def get_type(self): # renvoie le type de la tuile
        return self.type

    def change_type(self,new_type): # change le type de la tuile
        self.type = new_type

# ===========================================================================================

tile_map_objects = [] # Liste d'objets (tiles)

t1 = Tile("Ville",(0,0))
t2 = Tile("Foret",(-1,1))
t3 = Tile("Foret",(0,1))
t4 = Tile("Foret",(1,1))
t5 = Tile("Foret",(-1,0))
t6 = Tile("Foret",(1,0))
t7 = Tile("Foret",(-1,-1))
t8 = Tile("Foret",(0,-1))
t9 = Tile("Champs",(1,-1))

tile_map_objects.append(t1)
tile_map_objects.append(t2)
tile_map_objects.append(t3)
tile_map_objects.append(t4)
tile_map_objects.append(t5)
tile_map_objects.append(t6)
tile_map_objects.append(t7)
tile_map_objects.append(t8)
tile_map_objects.append(t9)

# ===========================================================================================


def get_tile_by_xy(xy): # Recuperer une tile par ses coos xy / type = tuple (x,y)
    for tile in tile_map_objects:
        if tile.get_xy() == xy:
            return tile

# exemple : On defini test au tuple des coos des cases autour de t1 puis on va chercher le type de la case en haut à gauche de t1 et celle en bas à droite

test = t1.get_tiles_arround()
print(get_tile_by_xy(test[0]).get_type())
print(get_tile_by_xy(test[7]).get_type())
