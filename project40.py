import pygame
import random

SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 36

pygame.init()

counter = 0

font = pygame.font.SysFont("Times New Roman", FONT_SIZE)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color("yellow"))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("very fun game")
bg_original = pygame.image.load("backround.jpg") 
backround = pygame.transform.scale(bg_original, (SCREEN_WIDTH, SCREEN_HEIGHT))
point_sound = pygame.mixer.Sound("point.mp3")

all_sprites = pygame.sprite.Group()
red_sprites = pygame.sprite.Group()

player = Sprite(pygame.Color("green"), 20, 30)
player.rect.x, player.rect.y = 50, 50
all_sprites.add(player)


def spawn_red_sprites():

    for s in red_sprites:
        all_sprites.remove(s)
    red_sprites.empty()
    
    for _ in range(7):
        s = Sprite(pygame.Color("red"), 20, 30)
        s.rect.x = random.randint(0, SCREEN_WIDTH - s.rect.width)
        s.rect.y = random.randint(0, SCREEN_HEIGHT - s.rect.height)
        all_sprites.add(s)
        red_sprites.add(s)

spawn_red_sprites()

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):
            running = False

    keys = pygame.key.get_pressed()
    dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
    dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
    player.move(dx, dy)


    if pygame.sprite.spritecollideany(player, red_sprites):
        counter += 1
        player.rect.x = 0
        player.rect.y = 0
        spawn_red_sprites()
        point_sound.play()

  
    screen.blit(backround, (0, 0))
    all_sprites.draw(screen)

    text_surface = font.render(f"score: {counter}", True, (255, 255, 0))
    screen.blit(text_surface, (0, 0)) 

    pygame.display.flip()
    clock.tick(90)

pygame.quit()