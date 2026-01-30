import pygame
from .base import Location
from config import WIDTH, HEIGHT

class Menu(Location):
    def enter(self):
        self.btn_play = pygame.Rect(WIDTH//2 - 100, 250, 200, 60)
        self.btn_how = pygame.Rect(WIDTH//2 - 100, 350, 200, 60)

    def update(self, keys, events):
        mouse_pos = pygame.mouse.get_pos()

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.btn_play.collidepoint(mouse_pos):
                    self.game.change_location("PLAY")
                elif self.btn_how.collidepoint(mouse_pos):
                    self.game.change_location("HOW_TO")
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    self.game.change_location("PLAY")
                if event.key == pygame.K_ESCAPE:
                    # Close game
                    pygame.quit()
                    import sys
                    sys.exit()

    def draw(self):
        screen = self.game.screen
        screen.fill((245, 245, 245))

        title = self.game.big_font.render("Escape from aliens 2056", True, (0, 0, 0))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))

        for r, t in [(self.btn_play, "ИГРАТЬ"), (self.btn_how, "КАК ИГРАТЬ")]:
            pygame.draw.rect(screen, (210, 210, 210), r)
            pygame.draw.rect(screen, (0, 0, 0), r, 2)
            txt = self.game.ui_font.render(t, True, (0, 0, 0))
            screen.blit(txt, txt.get_rect(center=r.center))