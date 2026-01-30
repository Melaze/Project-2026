import pygame
from .base import Location
from config import WIDTH, HEIGHT

class TechRoom(Location):
    def enter(self):
        self.items_generated = False
    
    def update(self, keys, events):
        g = self.game
        g.player.move(keys)
        
        # Generate items once
        if not self.items_generated:
            g.generate_items(["battery", "key"], count=6)
            self.items_generated = True

        door = pygame.Rect(WIDTH - 70, HEIGHT // 2 - 70, 60, 140)
        if g.player.rect.colliderect(door):
            g.change_location("BASE_INTERIOR")
            g.player.rect.left = 120
        
        # Collect items
        g.player.collect_items(g.items)
        g.items = [item for item in g.items if not item.collected]

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((40, 40, 45))

        # Horizontal pipes
        pygame.draw.rect(s, (70, 45, 30), (50, 180, WIDTH - 150, 60))
        pygame.draw.rect(s, (70, 45, 30), (50, 450, WIDTH - 150, 60))

        # Monitors with lights
        for i in range(4):
            x_p = 100 + i * 160
            for y_t in [240, 510]:
                monitor = pygame.Rect(x_p, y_t - 60, 80, 55)
                pygame.draw.rect(s, (0, 80, 160), monitor)
                pygame.draw.rect(s, (0, 220, 255), monitor, 2)
                pygame.draw.rect(s, (20, 20, 20), (x_p + 30, y_t - 5, 20, 5))
                # Power supply on the right
                pygame.draw.rect(s, (30, 30, 35), (x_p + 90, y_t - 70, 35, 70))
                pygame.draw.circle(s, (0, 255, 0), (x_p + 107, y_t - 15), 3)

        # Items
        for item in g.items:
            item.draw(s)

        # Door
        td = pygame.Rect(WIDTH - 70, HEIGHT // 2 - 70, 60, 140)
        pygame.draw.rect(s, (100, 50, 20), td)
        pygame.draw.circle(s, (255, 215, 0), (td.left + 15, td.centery), 6)

        g.player.draw(s)
