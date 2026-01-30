import pygame
import random
from .base import Location
from config import WIDTH, HEIGHT

class Forest(Location):
    def enter(self):
        self.game.forest_assets_generated = False

    def update(self, keys, events):
        g = self.game
        if not g.forest_assets_generated:
            self.generate_trees()
            g.forest_assets_generated = True
        
        g.player.move(keys)

        ramp = pygame.Rect(WIDTH - 180, 130, 120, 340)

        if g.player.rect.colliderect(ramp):
            g.change_location("UFO_INTERIOR")
            g.player.rect.center = (WIDTH // 2, HEIGHT - 150)

        if g.player.rect.left <= 0:
            g.change_location("CITY")
            g.room_index = 13
            g.city_assets_generated = False
            g.player.rect.right = WIDTH - 60

    def generate_trees(self):
        g = self.game
        g.forest_trees.clear()
        
        ufo_rect = pygame.Rect(WIDTH - 220, 70, 200, 400)
        for row in range(5):
            for col in range(7):
                tree = pygame.Rect(50 + col * 110, 50 + row * 110, 50, 50)
                if not tree.colliderect(ufo_rect):
                    g.forest_trees.append(tree)
        
        # Генерируем предметы вместо apples
        g.generate_items(["apple", "key", "battery"], count=12, exclude_rect=ufo_rect)

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((0, 150, 0))

        # Рисуем предметы
        for item in g.items:
            item.draw(s)

        for t in g.forest_trees:
            s.blit(g.tree_image, t)

        # UFO ramp
        ux, uy = WIDTH - 220, 70
        ramp = pygame.Rect(ux + 40, uy + 60, 120, 340)
        pygame.draw.polygon(s, (80, 80, 85), [(ux + 70, uy + 60), (ux + 130, uy + 60), (ux + 160, uy + 400), (ux + 40, uy + 400)])
        pygame.draw.ellipse(s, (100, 100, 105), (ux, uy, 200, 70))

        g.player.draw(s)
        
        # Собираем предметы
        g.player.collect_items(g.items)
        
        # Удаляем собранные предметы
        g.items = [item for item in g.items if not item.collected]

    def draw_apple(self, pos):
        pygame.draw.line(self.game.screen, (101, 67, 33), (pos[0], pos[1]), (pos[0] + 3, pos[1] - 8), 2)
        pygame.draw.circle(self.game.screen, (220, 0, 0), pos, 5)
