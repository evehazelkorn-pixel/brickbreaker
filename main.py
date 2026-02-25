#print("pls work")
import pygame
import random

pygame.init()
width, height = 800, 600
screen = pygame.display.set_mode((width, height))

class Player(pygame.sprite.Sprite):
    def __init__(self, image, start_pos, speed):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=start_pos)
        self.speed = speed

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > width:
            self.rect.right = width

class Brick(pygame.sprite.Sprite):
    def __init__(self, image, pos):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)

class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, color):
        super().__init__()
        self.radius = radius
        self.color = color
        self.speedx = 5
        self.speedy = 5
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)

    def update(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if self.rect.left <= 0 or self.rect.right >= width:
            self.speedx *= -1
        if self.rect.top <= 0:
            self.speedy *= -1

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, self.radius)

background_image = pygame.image.load("background.jpeg").convert_alpha()
background_image = pygame.transform.scale(background_image, (width, height))

brick_image = pygame.image.load("brick.png").convert_alpha()
brick_image = pygame.transform.scale(brick_image, (100, 50))

player_image = pygame.Surface((150, 20))
player_image.fill((255, 0, 0))

player = Player(player_image, (64, height - 20), 10)
ball = Ball(40, height - 40, 10, (0, 255, 0))

all_sprites = pygame.sprite.Group()
all_sprites.add(player)

bricks = pygame.sprite.Group()
rows = 4
columns = 5
padding = 10
near_wall_x = 120
near_wall_y = 50

for row in range(rows):
    for column in range(columns):
        x = near_wall_x + column * (brick_image.get_width() + padding)
        y = near_wall_y + row * (brick_image.get_height() + padding)
        bricks.add(Brick(brick_image, (x, y)))

font = pygame.font.SysFont("Arial", 48)
lose_font = pygame.font.SysFont("Arial", 100)
win_font = pygame.font.SysFont("Arial", 100)

clock = pygame.time.Clock()
lives = 3
score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background_image, (0, 0))

    all_sprites.update()
    all_sprites.draw(screen)

    bricks.draw(screen)

    ball.update()
    ball.draw(screen)

    if ball.rect.colliderect(player.rect):
        ball.speedy *= -1
        ball.rect.bottom = player.rect.top

    bricks_hit = pygame.sprite.spritecollide(ball, bricks, True)
    if bricks_hit:
        score += len(bricks_hit)
        ball.speedy *= -1

    if ball.rect.top > height:
        lives -= 1
        ball.rect.centerx = player.rect.centerx
        ball.rect.bottom = player.rect.top - 5
        ball.speedy = -5

    text_surface = font.render(f"Lives:{lives}", True, (255, 255, 255))
    score_surface = font.render(f"Score:{score}", True, (255, 255, 255))
    screen.blit(text_surface, (10, 10))
    screen. blit(score_surface,(10,60))

    if lives <= 0:
        lose_text = lose_font.render("YOU LOSE", True, (255, 255, 255))
        screen.blit(lose_text, (width // 2 - lose_text.get_width() // 2, height - 120))
        pygame.display.update()
        pygame.time.delay(2000)
        running = False

    if len(bricks) == 0 and lives > 0:
        win_text = win_font.render("YOU WIN", True, (255, 255, 255))
        screen.blit(win_text, (width // 2 - win_text.get_width() // 2, height - 120))
        pygame.display.update()
        pygame.time.delay(2000)
        running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
