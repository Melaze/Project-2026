import pygame
from .base import Location
from config import WIDTH, HEIGHT

class UFOControl(Location):
    def enter(self):
        self.items_generated = False
    
    def update(self, keys, events):
        g = self.game
        g.player.move(keys)
        
        # Generate items once
        if not self.items_generated:
            g.generate_items(["battery", "key"], count=8)
            self.items_generated = True

        back = pygame.Rect(20, HEIGHT - 250, 90, 130)
        if g.player.rect.colliderect(back):
            g.change_location("UFO_ROOM_3")
            g.player.rect.center = (WIDTH - 250, HEIGHT // 2)

        if g.player.rect.top < 300:
            g.player.rect.top = 300
        
        # Collect items
        g.player.collect_items(g.items)
        g.items = [item for item in g.items if not item.collected]

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((20, 20, 30))

        # Space background with stars
        pygame.draw.ellipse(s, (0, 0, 50), (50, -100, WIDTH - 100, 400))
        for star in g.stars:
            pygame.draw.circle(s, (255, 255, 255), star, 1)

        # Floor
        pygame.draw.rect(s, (60, 60, 70), (0, 300, WIDTH, HEIGHT - 300))
        pygame.draw.rect(s, (40, 40, 50), (0, 300, WIDTH, 40))

        # Back button (left bottom)
        ub = pygame.Rect(20, HEIGHT - 250, 90, 130)
        pygame.draw.rect(s, (100, 50, 20), ub)
        s.blit(g.font_durka.render("НАЗАД", True, (255, 255, 255)), (ub.x + 2, ub.centery - 15))

        # Control panels with lights
        for i in range(1, 10):
            for j in range(3):
                bx, by = 80 + i * 70, 360 + j * 60
                pygame.draw.rect(s, (30, 30, 30), (bx, by, 30, 30))
                color = (0, 200, 0) if (i + j) % 2 == 0 else (200, 0, 0)
                pygame.draw.circle(s, color, (bx + 15, by + 15), 5)

        # Items
        for item in g.items:
            item.draw(s)

        # Central reactor/core
        wx, wy = WIDTH // 2, HEIGHT - 150
        pygame.draw.rect(s, (100, 100, 110), (wx - 15, wy, 30, 150))
        pygame.draw.circle(s, (150, 150, 160), (wx, wy), 50, 10)
        pygame.draw.rect(s, (0, 255, 255), (wx - 40, wy - 5, 80, 10))
        pygame.draw.circle(s, (0, 255, 255), (wx, wy), 20)

        g.player.draw(s)
