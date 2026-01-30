import pygame
from .base import Location
from config import WIDTH, HEIGHT

class UFORoom3(Location):
    def enter(self):
        self.items_generated = False
    
    def update(self, keys, events):
        g = self.game
        g.player.move(keys)
        
        # Generate items once
        if not self.items_generated:
            g.generate_items(["battery", "key"], count=5)
            self.items_generated = True

        # Network door (right side)
        ud = pygame.Rect(WIDTH - 120 - 45, HEIGHT // 2 - 65, 90, 130)
        if g.player.rect.colliderect(ud):
            g.change_location("UFO_CONTROL_ROOM")
            g.player.rect.center = (WIDTH // 2, HEIGHT - 120)

        if g.player.rect.bottom >= HEIGHT:
            g.change_location("UFO_ROOM_2")
            g.player.rect.top = 80
        
        # Collect items
        g.player.collect_items(g.items)
        g.items = [item for item in g.items if not item.collected]

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((100, 100, 100))

        # Top bar
        pygame.draw.rect(s, (70, 70, 75), (0, 0, WIDTH, 20))

        # Side walls
        pygame.draw.rect(s, (70, 70, 75), (0, 0, 120, HEIGHT))
        pygame.draw.rect(s, (70, 70, 75), (WIDTH - 120, 0, 120, HEIGHT))

        # Items
        for item in g.items:
            item.draw(s)

        # Network control door
        ud = pygame.Rect(WIDTH - 120 - 45, HEIGHT // 2 - 65, 90, 130)
        pygame.draw.rect(s, (100, 50, 20), ud)
        s.blit(g.font_durka.render("СЕТЬ", True, (255, 255, 255)), (ud.x + 5, ud.centery - 15))

        g.player.draw(s)
