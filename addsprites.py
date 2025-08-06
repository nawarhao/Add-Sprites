import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rectangle Mayhem – No sys, No mercy")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

player_rect = pygame.Rect(100, 100, 60, 60)
npc_rect = pygame.Rect(300, 300, 60, 60)

speed = 5
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_rect.x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_rect.x += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_rect.y -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_rect.y += speed

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player_rect)
    pygame.draw.rect(screen, BLUE, npc_rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
