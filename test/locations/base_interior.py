import pygame
from .base import Location
from config import WIDTH, HEIGHT

class BaseInterior(Location):
    def enter(self):
        self.items_generated = False
    
    def update(self, keys, events):
        g = self.game
        g.player.move(keys)
        
        # Generate items once
        if not self.items_generated:
            g.generate_items(["battery", "key"], count=8)
            self.items_generated = True

        # Exit door (right)
        exit_door = pygame.Rect(WIDTH - 70, HEIGHT // 2 - 100, 60, 140)
        # Tech room door (left)
        tech_door = pygame.Rect(10, HEIGHT // 2 - 100, 60, 140)

        if g.player.rect.colliderect(exit_door):
            g.room_index = 13
            g.change_location("CITY")
            g.city_assets_generated = False
            g.player.rect.left = 100

        if g.player.rect.colliderect(tech_door):
            g.change_location("TECH_ROOM")
            g.player.rect.right = WIDTH - 120
        
        # Collect items
        g.player.collect_items(g.items)
        g.items = [item for item in g.items if not item.collected]

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((40, 40, 40))

        # Grid background
        for x in range(0, WIDTH, 40):
            pygame.draw.line(s, (50, 50, 50), (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 40):
            pygame.draw.line(s, (50, 50, 50), (0, y), (WIDTH, y), 1)

        # Tech room door (left)
        bd = pygame.Rect(10, HEIGHT // 2 - 100, 60, 140)
        pygame.draw.rect(s, (100, 50, 20), bd)
        pygame.draw.circle(s, (255, 215, 0), (bd.right - 15, bd.centery), 6)

        # Mirror/reactor display (center)
        tr = pygame.Rect(WIDTH // 2 - 150, HEIGHT // 2 + 80, 300, 120)
        pygame.draw.rect(s, (80, 60, 40), tr)
        mr = pygame.Rect(tr.x + 10, tr.y + 10, tr.width - 20, tr.height - 20)
        pygame.draw.rect(s, (190, 200, 170), mr)
        pygame.draw.circle(s, (255, 0, 0), (mr.left + 60, mr.top + 40), 5)
        pygame.draw.circle(s, (255, 0, 0), (mr.right - 80, mr.bottom - 35), 5)

        # Side panels
        pygame.draw.rect(s, (0, 60, 140), (100, 40, 80, 60))
        pygame.draw.rect(s, (0, 60, 140), (WIDTH - 180, 40, 80, 60))

        # Switches
        for ox in [220, WIDTH - 280]:
            pygame.draw.rect(s, (20, 20, 20), (ox, 115, 40, 10))
            pygame.draw.rect(s, (40, 30, 20), (ox, 120, 15, 8))

        # Vertical rack with lights
        rr = pygame.Rect(50, HEIGHT - 200, 70, 180)
        pygame.draw.rect(s, (60, 60, 70), rr)
        for i in range(4):
            gx, gy = rr.x + 15, rr.y + 25 + i * 40
            pygame.draw.line(s, (150, 150, 150), (gx, gy), (gx + 40, gy), 4)
            pygame.draw.rect(s, (10, 10, 10), (gx, gy - 8, 8, 16))
            pygame.draw.rect(s, (10, 10, 10), (gx + 32, gy - 8, 8, 16))

        # Exit door (right)
        ed = pygame.Rect(WIDTH - 70, HEIGHT // 2 - 100, 60, 140)
        pygame.draw.rect(s, (100, 50, 20), ed)
        pygame.draw.circle(s, (255, 215, 0), (ed.left + 15, ed.centery), 6)

        # Items
        for item in g.items:
            item.draw(s)

        g.player.draw(s)
