import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Уклонение от астероидов")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 50, 50)
BLUE = (50, 50, 255)
YELLOW = (255, 255, 0)
GREEN = (50, 255, 50)

player_width = 50
player_height = 30
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 80
player_speed = 8
player_score = 0

asteroids = []
asteroid_spawn_timer = 0
asteroid_speed = 5
asteroid_size = 30

stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(100)]

game_over = False
font_large = pygame.font.Font(None, 74)
font_small = pygame.font.Font(None, 36)

def draw_player(x, y):
    pygame.draw.polygon(screen, BLUE, [
        (x + player_width//2, y),  
        (x, y + player_height),     
        (x + player_width, y + player_height)  
    ])
    
    flame_offset = random.randint(0, 5)
    pygame.draw.polygon(screen, YELLOW, [
        (x + 15, y + player_height),
        (x + player_width//2, y + player_height + 15 + flame_offset),
        (x + player_width - 15, y + player_height)
    ])
    pygame.draw.polygon(screen, RED, [
        (x + 20, y + player_height),
        (x + player_width//2, y + player_height + 8 + flame_offset//2),
        (x + player_width - 20, y + player_height)
    ])

def draw_asteroid(x, y, size):
    pygame.draw.circle(screen, (139, 69, 19), (x, y), size)
    pygame.draw.circle(screen, (160, 82, 45), (x, y), size, 2)
    for _ in range(3):
        crater_x = x + random.randint(-size//3, size//3)
        crater_y = y + random.randint(-size//3, size//3)
        crater_r = random.randint(3, size//4)
        pygame.draw.circle(screen, (101, 67, 33), (crater_x, crater_y), crater_r)

def spawn_asteroid():
    x = random.randint(asteroid_size, WIDTH - asteroid_size)
    size = random.randint(15, 40)
    speed = random.uniform(3, 8)
    asteroids.append({
        'x': x,
        'y': -size,
        'size': size,
        'speed': speed
    })

def check_collision(player_x, player_y, asteroid):
    player_center_x = player_x + player_width // 2
    player_center_y = player_y + player_height // 2
    ast_x = asteroid['x']
    ast_y = asteroid['y']
    distance = ((player_center_x - ast_x) ** 2 + (player_center_y - ast_y) ** 2) ** 0.5
    return distance < (asteroid['size'] + 20)

def reset_game():
    global player_x, player_y, asteroids, asteroid_spawn_timer, game_over, player_score
    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 80
    asteroids = []
    asteroid_spawn_timer = 0
    game_over = False
    player_score = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_over:
                reset_game()
            if event.key == pygame.K_ESCAPE:
                running = False

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed

        player_x = max(0, min(player_x, WIDTH - player_width))

        asteroid_spawn_timer += 1
        if asteroid_spawn_timer >= max(10, 30 - player_score // 10):  # Сложность растёт
            spawn_asteroid()
            asteroid_spawn_timer = 0

        for asteroid in asteroids[:]:
            asteroid['y'] += asteroid['speed']

            if check_collision(player_x, player_y, asteroid):
                game_over = True

            if asteroid['y'] - asteroid['size'] > HEIGHT:
                asteroids.remove(asteroid)
                player_score += 1

    screen.fill(BLACK)

    for star_x, star_y in stars:
        brightness = random.randint(100, 255)
        pygame.draw.circle(screen, (brightness, brightness, brightness), (star_x, star_y), 1)
        stars = [(x, y) if random.random() > 0.01 else (random.randint(0, WIDTH), y) for (x, y) in stars]

    if not game_over:
        draw_player(player_x, player_y)

        for asteroid in asteroids:
            draw_asteroid(int(asteroid['x']), int(asteroid['y']), asteroid['size'])

        score_text = font_small.render(f"Счёт: {player_score}", True, WHITE)
        screen.blit(score_text, (10, 10))
    else:
        game_over_text = font_large.render("ИГРА ОКОНЧЕНА", True, RED)
        score_final_text = font_small.render(f"Финальный счёт: {player_score}", True, WHITE)
        restart_text = font_small.render("Нажми ПРОБЕЛ для перезапуска", True, GREEN)
        quit_text = font_small.render("Нажми ESC для выхода", True, GREEN)

        screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 100))
        screen.blit(score_final_text, (WIDTH//2 - score_final_text.get_width()//2, HEIGHT//2))
        screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 60))
        screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, HEIGHT//2 + 100))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()