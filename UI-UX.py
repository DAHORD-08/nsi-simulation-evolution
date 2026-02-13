import pygame
import sys
from tileClass import tile_map_objects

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

        # Centre de l'écran
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2

        # Boucle d'affichage des tuiles
        for tile in tile_map_objects:
            # Récupération des coordonnées (x, y)
            # x = -1 (gauche), 0 (centre), 1 (droite)
            # y = -1 (bas), 0 (centre), 1 (haut)
            val_x, val_y = tile.get_xy()
            tile_type = tile.get_type()

            # Axe 1 = Droite (+), Axe 2 = Haut (+), donc Gauche (-) et Bas (-)
            screen_x = center_x + (val_x * TILE_SIZE) - (TILE_SIZE // 2)
            screen_y = center_y - (val_y * TILE_SIZE) - (TILE_SIZE // 2)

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
