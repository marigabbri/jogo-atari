# main.py
import pygame
import sys
from settings import *
from sprites import Player, Asteroid, Bullet

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Atari Asteroids Clone")
        self.clock = pygame.time.Clock()
        self.font_name = pygame.font.match_font('arial')
        self.running = True

    def new(self):
        self.all_sprites = pygame.sprite.Group()
        self.asteroids = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        
        self.player = Player()
        self.all_sprites.add(self.player)
        
        self.score = 0
        self.spawn_timer = 0
        self.run()

    def run(self):
        self.playing = True
        while self.playing:
            self.clock.tick(FPS)
            self.events()
            self.update()
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if self.playing:
                    self.playing = False
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullet = self.player.shoot()
                    self.all_sprites.add(bullet)
                    self.bullets.add(bullet)

    def update(self):
        self.all_sprites.update()

        # Spawn asteroids
        self.spawn_timer += 1
        if self.spawn_timer >= ASTEROID_SPAWN_RATE:
            self.spawn_timer = 0
            asteroid = Asteroid()
            self.all_sprites.add(asteroid)
            self.asteroids.add(asteroid)

        # Check collisions (Bullet hits Asteroid)
        hits = pygame.sprite.groupcollide(self.asteroids, self.bullets, True, True)
        for hit in hits:
            self.score += 10

        # Check collisions (Player hits Asteroid)
        hits = pygame.sprite.spritecollide(self.player, self.asteroids, False)
        if hits:
            self.playing = False

        # Check if asteroid hit the bottom of the screen
        for asteroid in self.asteroids:
            if asteroid.rect.top > HEIGHT:
                self.playing = False

    def draw(self):
        self.screen.fill(BLACK)
        self.all_sprites.draw(self.screen)
        
        # Draw score at top left
        self.draw_text(self.screen, f"Score: {self.score}", 18, 50, 10)
        
        pygame.display.flip()

    def draw_text(self, surf, text, size, x, y):
        font = pygame.font.Font(self.font_name, size)
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x, y)
        surf.blit(text_surface, text_rect)

    def show_start_screen(self):
        self.screen.fill(BLACK)
        self.draw_text(self.screen, "ATARI ASTEROIDS", 48, WIDTH // 2, HEIGHT // 4)
        self.draw_text(self.screen, "Setas para mover, Espaço para atirar", 22, WIDTH // 2, HEIGHT // 2)
        self.draw_text(self.screen, "Pressione qualquer tecla para começar", 18, WIDTH // 2, HEIGHT * 3 / 4)
        pygame.display.flip()
        self.wait_for_key()

    def show_go_screen(self):
        if not self.running:
            return
        self.screen.fill(BLACK)
        self.draw_text(self.screen, "GAME OVER", 48, WIDTH // 2, HEIGHT // 4)
        self.draw_text(self.screen, f"Score: {self.score}", 22, WIDTH // 2, HEIGHT // 2)
        self.draw_text(self.screen, "Pressione qualquer tecla para jogar novamente", 18, WIDTH // 2, HEIGHT * 3 / 4)
        pygame.display.flip()
        self.wait_for_key()

    def wait_for_key(self):
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                    self.running = False
                if event.type == pygame.KEYUP:
                    waiting = False

if __name__ == '__main__':
    g = Game()
    g.show_start_screen()
    while g.running:
        g.new()
        g.show_go_screen()
    pygame.quit()
