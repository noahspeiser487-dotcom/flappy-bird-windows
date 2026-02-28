import json
import os
import random
import sys
import pygame

WIDTH, HEIGHT = 480, 720
FPS = 60
GRAVITY = 0.45
JUMP_FORCE = -8.2
PIPE_SPEED = 3
PIPE_GAP = 185
PIPE_SPAWN_MS = 1400
GROUND_H = 100
BIRD_X = 120

WHITE = (245, 245, 245)
BLACK = (25, 25, 25)
SKY = (120, 200, 255)
PIPE = (60, 180, 75)
GROUND = (220, 200, 150)
YELLOW = (255, 220, 0)
RED = (220, 70, 70)

HIGHSCORE_FILE = "highscore.json"


def load_highscore() -> int:
    if not os.path.exists(HIGHSCORE_FILE):
        return 0
    try:
        with open(HIGHSCORE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return int(data.get("highscore", 0))
    except Exception:
        return 0


def save_highscore(score: int):
    try:
        with open(HIGHSCORE_FILE, "w", encoding="utf-8") as f:
            json.dump({"highscore": score}, f)
    except Exception:
        pass


class Bird:
    def __init__(self):
        self.x = BIRD_X
        self.y = HEIGHT // 2
        self.vel = 0
        self.r = 18

    @property
    def rect(self):
        return pygame.Rect(int(self.x - self.r), int(self.y - self.r), self.r * 2, self.r * 2)

    def flap(self):
        self.vel = JUMP_FORCE

    def update(self):
        self.vel += GRAVITY
        self.y += self.vel

    def draw(self, screen):
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.r)
        pygame.draw.circle(screen, BLACK, (int(self.x + 6), int(self.y - 6)), 3)


class PipePair:
    def __init__(self, x):
        self.x = x
        self.w = 72
        center = random.randint(180, HEIGHT - GROUND_H - 180)
        self.top_h = center - PIPE_GAP // 2
        self.bottom_y = center + PIPE_GAP // 2
        self.passed = False

    @property
    def top_rect(self):
        return pygame.Rect(int(self.x), 0, self.w, self.top_h)

    @property
    def bottom_rect(self):
        return pygame.Rect(int(self.x), self.bottom_y, self.w, HEIGHT - GROUND_H - self.bottom_y)

    def update(self):
        self.x -= PIPE_SPEED

    def offscreen(self):
        return self.x + self.w < 0

    def draw(self, screen):
        pygame.draw.rect(screen, PIPE, self.top_rect, border_radius=8)
        pygame.draw.rect(screen, PIPE, self.bottom_rect, border_radius=8)


def draw_text(screen, text, size, x, y, color=BLACK, center=True):
    font = pygame.font.SysFont("Segoe UI", size, bold=True)
    surf = font.render(text, True, color)
    rect = surf.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surf, rect)


def main():
    pygame.init()
    pygame.display.set_caption("Flappy Bird")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    bird = Bird()
    pipes = []
    spawn_timer = 0
    score = 0
    highscore = load_highscore()
    game_over = False
    started = False

    running = True
    while running:
        dt = clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if not started and event.key in (pygame.K_SPACE, pygame.K_UP):
                    started = True
                    bird.flap()
                elif not game_over and event.key in (pygame.K_SPACE, pygame.K_UP):
                    bird.flap()
                elif game_over and event.key == pygame.K_r:
                    bird = Bird()
                    pipes = []
                    spawn_timer = 0
                    score = 0
                    game_over = False
                    started = False

        if started and not game_over:
            bird.update()
            spawn_timer += dt
            if spawn_timer >= PIPE_SPAWN_MS:
                spawn_timer = 0
                pipes.append(PipePair(WIDTH + 30))

            for p in pipes:
                p.update()
                if not p.passed and p.x + p.w < bird.x:
                    p.passed = True
                    score += 1

            pipes = [p for p in pipes if not p.offscreen()]

            if bird.y - bird.r <= 0 or bird.y + bird.r >= HEIGHT - GROUND_H:
                game_over = True

            bird_rect = bird.rect
            for p in pipes:
                if bird_rect.colliderect(p.top_rect) or bird_rect.colliderect(p.bottom_rect):
                    game_over = True
                    break

            if game_over and score > highscore:
                highscore = score
                save_highscore(highscore)

        # Draw
        screen.fill(SKY)
        for p in pipes:
            p.draw(screen)

        pygame.draw.rect(screen, GROUND, (0, HEIGHT - GROUND_H, WIDTH, GROUND_H))
        bird.draw(screen)

        draw_text(screen, f"Score: {score}", 28, 16, 16, BLACK, center=False)
        draw_text(screen, f"Highscore: {highscore}", 22, 16, 50, BLACK, center=False)

        if not started and not game_over:
            draw_text(screen, "Flappy Bird", 52, WIDTH // 2, HEIGHT // 3)
            draw_text(screen, "Drücke SPACE oder ↑", 28, WIDTH // 2, HEIGHT // 3 + 60)
            draw_text(screen, "um zu starten", 24, WIDTH // 2, HEIGHT // 3 + 95)

        if game_over:
            draw_text(screen, "Game Over", 58, WIDTH // 2, HEIGHT // 3, RED)
            draw_text(screen, "Drücke R für Neustart", 28, WIDTH // 2, HEIGHT // 3 + 60)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
