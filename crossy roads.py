import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
LANE_HEIGHT = 50

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 28)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 50))
        self.powerups = {'shield': False}

    def update(self, keys):
        # Change color if shield active for visual feedback
        if self.powerups.get('shield', False):
            self.image.fill((0, 255, 255))  # Cyan when shield is active
        else:
            self.image.fill((0, 255, 0))  # Green normally

        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
        if keys[pygame.K_UP]:
            self.rect.y -= 5
        if keys[pygame.K_DOWN]:
            self.rect.y += 5
        self.rect.clamp_ip(screen.get_rect())


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, lane, speed):
        super().__init__()
        self.image = pygame.Surface((80, LANE_HEIGHT - 10))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.y = lane * LANE_HEIGHT
        self.rect.x = random.choice([-100, WIDTH + 100])
        self.speed = speed if self.rect.x == -100 else -speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.right < 0 or self.rect.left > WIDTH:
            self.kill()


class PowerUp(pygame.sprite.Sprite):
    def __init__(self, lane):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill((0, 0, 255))
        self.rect = self.image.get_rect()
        self.rect.y = lane * LANE_HEIGHT + 10
        self.rect.x = random.randint(100, WIDTH - 130)

    def update(self):
        pass


def draw_ui(level, score, lives):
    screen.blit(font.render(f"Level: {level}", True, (0, 0, 0)), (10, 10))
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 40))
    screen.blit(font.render(f"Lives: {lives}", True, (0, 0, 0)), (10, 70))


def main():
    running = True
    level = 1
    score = 0
    lives = 3
    player = Player()
    player_group = pygame.sprite.Group(player)
    obstacles = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    spawn_timer = 0
    power_timer = 0

    while running:
        clock.tick(FPS)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        player_group.update(keys)
        obstacles.update()
        powerups.update()

        # Spawn obstacles more frequently as level increases
        spawn_timer += 1
        if spawn_timer > max(30, 120 - level * 10):
            for lane in range(level):
                if random.random() < 0.4:  # chance for an obstacle
                    obstacles.add(Obstacle(lane + 1, speed=5 + level * 2))
            spawn_timer = 0

        # Power-up spawn
        power_timer += 1
        if power_timer > 400 and random.random() < 0.4:
            lane = random.randint(1, level)
            powerups.add(PowerUp(lane))
            power_timer = 0

        screen.fill((200, 220, 255))
        draw_ui(level, score, lives)
        player_group.draw(screen)
        obstacles.draw(screen)
        powerups.draw(screen)

        # Collision and scoring with shield logic
        collided_obstacles = pygame.sprite.spritecollide(player, obstacles, True)
        if collided_obstacles:
            if player.powerups.get('shield', False):
                # Shield absorbs all hits this frame
                player.powerups['shield'] = False
            else:
                lives -= 1
                if lives <= 0:
                    running = False

        # Collect power-ups
        if pygame.sprite.spritecollide(player, powerups, True):
            player.powerups['shield'] = True

        # Check if player reached top
        if player.rect.top <= 0:
            score += 100 * level
            level += 1
            player.rect.center = (WIDTH // 2, HEIGHT - 50)
            obstacles.empty()
            powerups.empty()

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
