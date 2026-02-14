# Class de Sacha

class Tile:

    def __init__(self,type,xy,i_bio=0,i_richesse=0,i_prod=0,i_demo=0): # type(str) : (Ville,Foret,Champs...) / xy(tuple) : (x,y)
        self.type = type
        self.xy = xy
        self.i_bio = i_bio
        self.i_richesse = i_richesse
        self.i_prod = i_prod
        self.i_demo = i_demo

    def __repr__(self):
        return str(self.type) + ' / ' + str(self.xy)

    def __str__(self):
        return str(self.type) + ' / ' + str(self.xy)

    def get_xy(self): # renvoie coordonnées de la tuile (tuple)
        return self.xy

    def get_tiles_pos_arround(self): # renvoie les coordonnées de toutes les tuiles autour dans un tuple de tuples :

        ''' Indices Tuples autours :

                    0 1 2
                    3 X 4
                    5 6 7
        '''
        return ((self.xy[0] - 1,self.xy[1] + 1),(self.xy[0],self.xy[1] + 1),(self.xy[0] + 1,self.xy[1] + 1),(self.xy[0] - 1,self.xy[1]),(self.xy[0] + 1,self.xy[1]),(self.xy[0] - 1,self.xy[1] - 1),(self.xy[0],self.xy[1] - 1),(self.xy[0] + 1,self.xy[1] - 1))

    def get_type(self): # renvoie le type de la tuile
        return self.type

    def get_one_tile(self,where): # permet de recup une tuile (l'objet) en fonction de sa pos en str 'XX' : (T = Top / M = Mid / L = Left / R = Right)

        if where == 'TL':
            xy_tile = self.get_tiles_pos_arround()[0]
        if where == 'TM':
            xy_tile = self.get_tiles_pos_arround()[1]
        if where == 'TR':
            xy_tile = self.get_tiles_pos_arround()[2]
        if where == 'ML':
            xy_tile = self.get_tiles_pos_arround()[3]
        if where == 'MR':
            xy_tile = self.get_tiles_pos_arround()[4]
        if where == 'BL':
            xy_tile = self.get_tiles_pos_arround()[5]
        if where == 'BM':
            xy_tile = self.get_tiles_pos_arround()[6]
        if where == 'BR':
            xy_tile = self.get_tiles_pos_arround()[7]

        for tile in tile_map_objects:
            if tile.get_xy() == xy_tile:
                return tile

    def change_type(self,new_type): # change le type de la tuile
        self.type = new_type

    def get_tiles_objects_arround(self): # Renvoie un tuple des objets tuiles autour
        return (self.get_one_tile('TL'),self.get_one_tile('TM'),self.get_one_tile('TR'),self.get_one_tile('ML'),self.get_one_tile('MR'),self.get_one_tile('BL'),self.get_one_tile('BM'),self.get_one_tile('BR'))

    def get_tiles_objects_en_croix(self): # Renvoie un tuple des objets tuiles en croix
        return (self.get_one_tile('TM'),self.get_one_tile('ML'),self.get_one_tile('MR'),self.get_one_tile('BM'))

    def get_i_bio(self): # get indice bio
        return self.i_bio

    def get_i_richesse(self): # get indice richesse
        return self.i_richesse

    def get_i_prod(self): # get indice production
        return self.i_prod

    def get_i_demo(self): # get indice demographique
        return self.i_demo

    def update_i_bio(self,val): # modif indice bio
        self.i_bio += val

    def update_i_richesse(self,val): # modif indice richesse
        self.i_richesse += val

    def update_i_prod(self,val): # modif indice prod
        self.i_prod += val

    def update_i_demo(self,val): # modif indice demo
        self.i_demo += val

    def set_i_bio(self,val): # modif indice bio
        self.i_bio = val

    def set_i_richesse(self,val): # modif indice richesse
        self.i_richesse = val

    def set_i_prod(self,val): # modif indice prod
        self.i_prod = val

    def set_i_demo(self,val): # modif indice demo
        self.i_demo = val

# ===========================================================================================

tile_map_objects = [] # Liste d'objets (tiles)

t1 = Tile("Ville",(0,0))
t2 = Tile("Foret",(-1,1))
t3 = Tile("Foret",(0,1))
t4 = Tile("Foret",(1,1))
t5 = Tile("Foret",(-1,0))
t6 = Tile("Foret",(1,0))
t7 = Tile("Foret",(-1,-1))
t8 = Tile("Champs",(0,-1))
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

# exemple : On viens recuperer les type de la case en haut à droite et celle en bas à gauche

print(t1.get_one_tile("TL").get_type())
print(t1.get_one_tile("BR").get_type())

# Deplacement de la tuile centrale à celle du mid bas puis vers celle du top droit de celle ci puis type de celle à la droite de cette nouvelle
print(t1.get_one_tile("BM").get_one_tile("TR").get_one_tile("ML").get_type())