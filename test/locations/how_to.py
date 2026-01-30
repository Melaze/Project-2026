import pygame
from .base import Location
from config import WIDTH, HEIGHT


class HowTo(Location):
    def enter(self):
        self.btn_back = pygame.Rect(20, 20, 120, 50)

    def update(self, keys, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.btn_back.collidepoint(pygame.mouse.get_pos()):
                    self.game.change_location("MENU")
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                    self.game.change_location("MENU")

    def draw(self):
        s = self.game.screen
        s.fill((245, 245, 245))

        title = self.game.big_font.render("КАК ИГРАТЬ", True, (0, 0, 0))
        s.blit(title, (WIDTH//2 - title.get_width()//2, 80))

        lines = [
            "Двигайтесь: WASD или стрелки",
            "R — сбросить игру",
            "Enter/Space — начать игру из меню",
            "Esc/Backspace — вернуться в меню",
        ]

        for i, t in enumerate(lines):
            txt = self.game.ui_font.render(t, True, (0, 0, 0))
            s.blit(txt, (60, 180 + i * 40))

        pygame.draw.rect(s, (210, 210, 210), self.btn_back)
        txt = self.game.ui_font.render("НАЗАД", True, (0, 0, 0))
        s.blit(txt, txt.get_rect(center=self.btn_back.center))
