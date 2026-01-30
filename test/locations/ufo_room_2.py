import pygame
from .base import Location
from config import WIDTH, HEIGHT

class UFORoom2(Location):
    def enter(self):
        self.items_generated = False
    
    def update(self, keys, events):
        g = self.game
        g.player.move(keys)
        
        # Generate items once
        if not self.items_generated:
            g.generate_items(["battery", "key"], count=5)
            self.items_generated = True

        if g.player.rect.top <= 0:
            g.change_location("UFO_ROOM_3")
            g.player.rect.bottom = HEIGHT - 80

        if g.player.rect.bottom >= HEIGHT:
            g.change_location("UFO_INTERIOR")
            g.player.rect.top = 80
        
        # Collect items
        g.player.collect_items(g.items)
        g.items = [item for item in g.items if not item.collected]

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((100, 100, 100))

        # Side walls
        pygame.draw.rect(s, (70, 70, 75), (0, 0, 120, HEIGHT))
        pygame.draw.rect(s, (70, 70, 75), (WIDTH - 120, 0, 120, HEIGHT))

        # Items
        for item in g.items:
            item.draw(s)

        g.player.draw(s)
