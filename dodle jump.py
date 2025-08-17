import pygame
import random
import sys

# Screen dimensions
WIDTH, HEIGHT = 400, 600

# Platform constants
PLATFORM_WIDTH = 60
PLATFORM_HEIGHT = 10
PLATFORM_COLOR = (0, 200, 0)

# Player constants (smaller cube)
PLAYER_WIDTH = 20
PLAYER_HEIGHT = 20
PLAYER_COLOR = (0, 0, 255)

# Physics
GRAVITY = 0.4
JUMP_STRENGTH = 10

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doodle Jump Clone")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 36)

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT))
        self.image.fill(PLATFORM_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.vel_y = 0
        self.on_platform = False  # Tracks if player is standing on platform

    def update(self, platforms):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5

        self.vel_y += GRAVITY
        self.rect.y += int(self.vel_y)

        landed = False
        if self.vel_y > 0:  # Only check collision while falling
            hits = pygame.sprite.spritecollide(self, platforms, False)
            if hits:
                if not self.on_platform:
                    self.on_platform = True
                    landed = True  # Player just landed
                self.rect.bottom = hits[0].rect.top
                self.vel_y = -JUMP_STRENGTH
            else:
                self.on_platform = False
        else:
            self.on_platform = False

        # Keep player within horizontal bounds
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > WIDTH: self.rect.right = WIDTH

        return landed

# Create sprite groups
platforms = pygame.sprite.Group()
player = Player()

# Initial platforms
for i in range(8):
    plat = Platform(random.randint(0, WIDTH - PLATFORM_WIDTH), i * (HEIGHT // 8))
    platforms.add(plat)

score = 0
highest_y = player.rect.y

game_over = False

while True:
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not game_over:
        # Scroll platforms down as player jumps up
        if player.rect.top < HEIGHT // 3:
            player.rect.y += abs(player.vel_y)
            for plat in platforms:
                plat.rect.y += abs(player.vel_y)
                if plat.rect.top > HEIGHT:
                    plat.kill()
                    new_plat = Platform(random.randint(0, WIDTH - PLATFORM_WIDTH), -PLATFORM_HEIGHT)
                    platforms.add(new_plat)

        landed = player.update(platforms)
        if landed:
            score += 1

        # Update score based on highest position reached (optional additional scoring)
        if player.rect.y < highest_y:
            highest_y = player.rect.y
            score = max(score, HEIGHT - highest_y)

        platforms.draw(screen)
        screen.blit(player.image, player.rect)

        # Draw score
        score_text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(score_text, (10, 10))

        if player.rect.top > HEIGHT:
            game_over = True
    else:
        # Draw "Game Over" message
        text = font.render("Game Over! You fell.", True, (255, 0, 0))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))

    pygame.display.flip()
    clock.tick(60)
