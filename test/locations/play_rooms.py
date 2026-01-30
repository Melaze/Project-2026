import pygame
import random
from .base import Location
from config import WIDTH, HEIGHT, WIN_ROOM

class PlayRooms(Location):
    def enter(self):
        self.game.room_index = 0
        self.game.next_door_type = random.choice(["top", "left", "right"])
        self.doors = {}

    def update(self, keys, events):
        g = self.game
        g.player.move(keys)

        # Выход в меню по Esc
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    g.change_location("MENU")
                    return

        if g.room_index > WIN_ROOM:
            # When player finishes play rooms, proceed to city in "deep" mode
            # set to 11 so City treats it as deep (allows transitions to FOREST/BASE_INTERIOR)
            g.room_index = 11
            g.change_location("CITY")
            return

        dw, dh = 110, 130
        self.doors = {
            "top": pygame.Rect(WIDTH//2-dw//2, 0, dw, dh),
            "left": pygame.Rect(0, HEIGHT//2-dh//2, 45, dh),
            "right": pygame.Rect(WIDTH-45, HEIGHT//2-dh//2, 45, dh),
            "bottom": pygame.Rect(WIDTH//2-dw//2, HEIGHT-dh, dw, dh)
        }

        for d_type, rect in self.doors.items():
            if d_type == "bottom" and g.room_index == 0:
                continue
            if g.player.rect.colliderect(rect):
                if d_type == g.next_door_type:
                    g.room_index += 1
                    g.next_door_type = random.choice(["top", "left", "right"])
                    g.player.rect.center = (WIDTH//2, HEIGHT//2)
                elif d_type == "bottom":
                    g.room_index -= 1
                    g.player.rect.center = (WIDTH//2, HEIGHT//2)

    def draw(self):
        g = self.game
        g.screen.fill((245, 245, 245))
        for rect in self.doors.values():
            pygame.draw.rect(g.screen, (100, 50, 20), rect)
        g.player.draw(g.screen)
