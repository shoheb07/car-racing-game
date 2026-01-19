import pygame
import random
import sys

# ---------- INITIAL SETUP ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# ---------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GRAY = (100, 100, 100)

# ---------- PLAYER ----------
car_width, car_height = 50, 90
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 20
car_speed = 7

# ---------- OBSTACLE ----------
obs_width, obs_height = 50, 90
obs_x = random.randint(100, WIDTH - 150)
obs_y = -100
obs_speed = 6

score = 0

# ---------- FUNCTIONS ----------
def draw_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def game_over():
    screen.fill(BLACK)
    draw_text("GAME OVER", WIDTH//2 - 100, HEIGHT//2 - 40)
    draw_text(f"Score: {score}", WIDTH//2 - 80, HEIGHT//2)
    pygame.display.update()
    pygame.time.delay(3000)
    pygame.quit()
    sys.exit()

# ---------- GAME LOOP ----------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 100:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < WIDTH - 150:
        car_x += car_speed

    obs_y += obs_speed
    if obs_y > HEIGHT:
        obs_y = -100
        obs_x = random.randint(100, WIDTH - 150)
        score += 1
        obs_speed += 0.2

    car_rect = pygame.Rect(car_x, car_y, car_width, car_height)
    obs_rect = pygame.Rect(obs_x, obs_y, obs_width, obs_height)

    if car_rect.colliderect(obs_rect):
        game_over()

    # ---------- DRAW ----------
    screen.fill(GRAY)

    # Road
    pygame.draw.rect(screen, BLACK, (80, 0, WIDTH - 160, HEIGHT))

    # Player car
    pygame.draw.rect(screen, RED, car_rect)

    # Obstacle
    pygame.draw.rect(screen, WHITE, obs_rect)

    draw_text(f"Score: {score}", 10, 10)

    pygame.display.update()
    clock.tick(60)
