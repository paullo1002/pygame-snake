import pygame as pg
import random
import time

# --- CONSTANTES DE SETUP ---
SCREEN_WIDTH = 1272
SCREEN_HEIGHT = 720
FPS = 60 # Velocidade de renderização da tela
# ---------------------------

# Inicializa o Pygame e cria a tela e o relógio
pg.init()
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption("Snake Game (Pygame Puro)")
clock = pg.time.Clock()
# ----------------------------------------


class Snake_Game:
    def __init__(self):
        # Game Colors
        self.color = {
            'black': (  0,    0,    0),
            'gray':  (150, 150, 150),
            'white': (255, 255, 255),
            'red':   (255,    0,    0),
            'green': (  0, 255,    0),
            'blue':  (  0,    0, 255)
        }

        # Init score font
        self.font = pg.font.SysFont("Courier New", 50, bold=True)
        
        # --- Configuração do Timer para a velocidade da cobra ---
        self.SNAKE_MOVE_EVENT = pg.USEREVENT + 1 
        self.snake_speed_ms = 150 # Movimento a cada 150ms (velocidade da cobra)
        pg.time.set_timer(self.SNAKE_MOVE_EVENT, self.snake_speed_ms)

        self.map_size = (53, 30)
        # Inicializando o mapa de forma mais limpa
        self.map = [[''] * self.map_size[0] for _ in range(self.map_size[1])]
        
        self.apple_position = (10, 10)
        self.snake_position = [] 
        self.snake_direction = (1, 0)
        self.score = 0
        self.countdown = -1 
        self.end_game = False
        self.key_pressed = False
        self.key_pressed_log = ''
        
        self.reset_game() 

    def snake_change_direction(self, key):
        # Mapeando chaves do Pygame.key.name() para direções
        if key == 'w' or key == 'up':
             if self.snake_direction != (0, 1):
                self.snake_direction = (0, -1)
        elif key == 'a' or key == 'left':
            if self.snake_direction != (1, 0):
                self.snake_direction = (-1, 0)
        elif key == 's' or key == 'down':
            if self.snake_direction != (0, -1):
                self.snake_direction = (0, 1)
        elif key == 'd' or key == 'right':
            if
