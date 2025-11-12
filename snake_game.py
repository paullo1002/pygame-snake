import pygame as pg
import random
import time

# --- CONSTANTES DE SETUP ---
SCREEN_WIDTH = 1272
SCREEN_HEIGHT = 720
FPS = 60 # Velocidade de renderização da tela, pode aumentar ou diminuir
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
            if self.snake_direction != (-1, 0):
                self.snake_direction = (1, 0)

    def draw_map_elements(self, window):
        # Square side size
        side = SCREEN_HEIGHT / self.map_size[1] 

        for y in range(self.map_size[1]):
            for x in range(self.map_size[0]):
                # Desenha quadrado da cobra
                if self.map[y][x] == 's':
                    pg.draw.rect(window, self.color['green'], (x * side , y * side, side, side))
                # Desenha quadrado da maçã
                if self.map[y][x] == 'a':
                    pg.draw.rect(window, self.color['red'], (x * side , y * side, side, side))

    def update_snake_position(self, snake):
        # Cria a nova cabeça na direção atual
        new_head_x = self.snake_position[0][0] + self.snake_direction[0]
        new_head_y = self.snake_position[0][1] + self.snake_direction[1]
        new_head = (new_head_x, new_head_y)
        
        # Move o corpo: insere a nova cabeça
        self.snake_position.insert(0, new_head)

    def sort_apple_position(self):
        map_x = self.map_size[0]
        map_y = self.map_size[1]
        
        # Garante que a maçã não nasça no corpo da cobra
        while True:
            x = random.randint(0, map_x - 1)
            y = random.randint(0, map_y - 1)
            new_apple_position = (x, y)
            if new_apple_position not in self.snake_position:
                self.apple_position = new_apple_position
                break

    def clear_map(self, target_map):
        for y in range(len(target_map)):
            for x in range(len(target_map[0])):
                target_map[y][x] = ''

    def add_snake_position(self, map_size, snake):
        # Marca a posição da cobra no mapa
        for x, y in snake:
            if 0 <= y < map_size[1] and 0 <= x < map_size[0]:
                self.map[y][x] = 's'

    def add_apple_position(self, map_size, apple):
        # Marca a posição da maçã no mapa
        x, y = apple
        if 0 <= y < map_size[1] and 0 <= x < map_size[0]:
            self.map[y][x] = 'a'

    def snake_get_apple(self):
        # Checa se a cabeça comeu a maçã
        if self.snake_position[0] == self.apple_position:
            # Se comeu, a cauda NÃO é removida (a cobra cresce)
            self.sort_apple_position()
            self.score += 1
            return True
        else:
            # Se não comeu, a cauda é removida
            self.snake_position.pop()
            return False

    def draw_score(self, window):
        score_text = self.font.render('Score: ' + str(self.score), True, self.color['white'])
        window.blit(score_text, (0, 0))

    def check_end_of_game(self):
        head = self.snake_position[0]
        
        # 1. Checa se saiu da tela
        if head[0] < 0 or head[1] < 0 or head[0] >= self.map_size[0] or head[1] >= self.map_size[1]:
            self.end_game = True

        # 2. Checa se bateu no próprio corpo
        for segment in self.snake_position[1:]:
            if head == segment:
                self.end_game = True

    def draw_end_game(self, window):
        if self.end_game:
            end_text = self.font.render('GAME OVER', True, self.color['red'])
            score_text = self.font.render(f'Final Score: {self.score}', True, self.color['white'])
            
            center_x, center_y = window.get_width() // 2, window.get_height() // 2

            window.blit(end_text, end_text.get_rect(center=(center_x, center_y - 50)))
            restart_text = self.font.render('Press SPACE to Restart', True, self.color['gray'])
            window.blit(restart_text, restart_text.get_rect(center=(center_x, center_y + 100)))

    def reset_game(self):
        self.end_game = False
        self.score = 0
        start_x = self.map_size[0] // 2
        start_y = self.map_size[1] // 2
        self.snake_position = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)] 
        self.snake_direction = (1, 0) # Começa movendo para a direita
        self.countdown = -1 
        self.sort_apple_position()
        self.key_pressed = False
        self.key_pressed_log = ''
        pg.time.set_timer(self.SNAKE_MOVE_EVENT, self.snake_speed_ms)


# -------------------------------------------------------------
# --- LOOP PRINCIPAL (Pygame Puro) ---
# -------------------------------------------------------------

snake_game = Snake_Game()
running = True

while running:
    # 1. TRATAMENTO DE EVENTOS
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
            
        # Evento de movimento da cobra (timer customizado)
        if event.type == snake_game.SNAKE_MOVE_EVENT and not snake_game.end_game:
            snake_game.update_snake_position(snake_game.snake_position)
            snake_game.snake_get_apple()
            snake_game.check_end_of_game()
            snake_game.key_pressed = False 

        # Evento de pressionar tecla
        if event.type == pg.KEYDOWN:
            key_name = pg.key.name(event.key)
            
            # Reiniciar o jogo
            if snake_game.end_game and key_name == 'space':
                snake_game.reset_game()
                
            # Input de direção
            elif not snake_game.end_game and snake_game.key_pressed == False:
                snake_game.snake_change_direction(key_name)
                snake_game.key_pressed = True


    # 2. LÓGICA DE JOGO E DESENHO
    
    screen.fill(snake_game.color['black'])

    snake_game.clear_map(snake_game.map)
    snake_game.add_snake_position(snake_game.map_size, snake_game.snake_position)
    snake_game.add_apple_position(snake_game.map_size, snake_game.apple_position)
    snake_game.draw_map_elements(screen)
    snake_game.draw_score(screen)
    
    if snake_game.end_game:
        snake_game.draw_end_game(screen)


    # 3. ATUALIZAÇÃO DA TELA
    pg.display.flip() 
    clock.tick(FPS) 

pg.quit()
quit()
