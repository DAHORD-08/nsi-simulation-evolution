import pygame
import sys
import os
import types

# --- Importation sécurisée de tileClass ---
# Le fichier tileClass.py contient une erreur d'exécution à la fin (print sur un NoneType).
# Comme nous ne pouvons pas modifier ce fichier, nous l'importons manuellement en attrapant l'erreur.

module_name = 'tileClass'
file_path = os.path.join(os.path.dirname(__file__), f'{module_name}.py')

tile_module = types.ModuleType(module_name)
sys.modules[module_name] = tile_module

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        code = f.read()
    exec(code, tile_module.__dict__)
except AttributeError:
    print("Info : Erreur dans tileClass.py ignorée.")
except Exception as e:
    print(f"Erreur critique lors du chargement de {module_name} : {e}")
    sys.exit(1)

tile_map_objects = tile_module.tile_map_objects

# Initialisation de Pygame
pygame.init()

# --- Constantes ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 120  # Taille d'une tuile en pixels

# Couleurs (R, G, B)
BG_COLOR = (30, 30, 30)       # Fond gris foncé
TEXT_COLOR = (0, 0, 0)        # Texte noir
BORDER_COLOR = (0, 0, 0)      # Bordure noire

# Couleurs spécifiques selon le type de tuile
TYPE_COLORS = {
    "Ville": (169, 169, 169),   # Gris
    "Foret": (34, 139, 34),     # Vert Forêt
    "Champs": (255, 215, 0),    # Jaune Blé
    "Rien": (245, 245, 245)     # Blanc cassé
}

def main():
    # Création de la fenêtre
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulation Evolution - Grille 3x3")
    
    # Police d'écriture
    font = pygame.font.SysFont('Arial', 20, bold=True)
    
    clock = pygame.time.Clock()
    running = True

    while running:
        # Gestion des événements (fermeture de la fenêtre)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Remplissage du fond
        screen.fill(BG_COLOR)

        # Calcul du point de départ pour centrer la grille 3x3
        grid_width = 3 * TILE_SIZE
        grid_height = 3 * TILE_SIZE
        start_x = (SCREEN_WIDTH - grid_width) // 2
        start_y = (SCREEN_HEIGHT - grid_height) // 2

        # Boucle d'affichage des tuiles
        for tile in tile_map_objects:
            # Récupération des coordonnées : (Ligne, Colonne)
            # logic_row correspond à l'axe Y (vertical)
            # logic_col correspond à l'axe X (horizontal)
            logic_row, logic_col = tile.get_xy()
            tile_type = tile.get_type()

            screen_x = start_x + (logic_col * TILE_SIZE)
            screen_y = start_y + (logic_row * TILE_SIZE)

            # Dessin du rectangle
            color = TYPE_COLORS.get(tile_type, (255, 0, 255)) # Violet si type inconnu
            rect = pygame.Rect(screen_x, screen_y, TILE_SIZE, TILE_SIZE)
            
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 3)

            # Affichage du type de tuile au centre
            text_surf = font.render(tile_type, True, TEXT_COLOR)
            text_rect = text_surf.get_rect(center=rect.center)
            screen.blit(text_surf, text_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
