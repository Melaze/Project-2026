import pygame
import random
from .base import Location
from config import WIDTH, HEIGHT

class City(Location):
    def enter(self):
        self.generated = False

    def generate(self):
        g = self.game
        is_deep = (g.room_index == 13)
        side_w = 180
        
        g.buildings.clear()
        g.trees.clear()

        # Buildings
        for i in range(6):
            if i % 2 == 0:
                side_x = random.randint(WIDTH - 160, WIDTH - 130)
                if not (is_deep and i < 3):
                    g.buildings.append(pygame.Rect(side_x, i * 110, 130, 90))
                    if not is_deep or i > 3:
                        g.buildings.append(pygame.Rect(random.randint(0, 30), i * 110, 130, 90))

        # Генерируем предметы вместо старой системы
        exclude_rect = g.exit_building if g.room_index == 10 else None
        item_types = ["apple", "bottle", "key", "battery"]
        g.generate_items(item_types, count=15, exclude_rect=exclude_rect)

        # Trees
        for i in range(6):
            if i % 2 != 0:
                tw, th = 50, 50
                offset = (130 - tw) // 2
                if is_deep:
                    if i > 2:
                        g.trees.append(pygame.Rect(random.randint(WIDTH - 160, WIDTH - 130) + offset, i * 110, tw, th))
                        g.trees.append(pygame.Rect(random.randint(0, 30) + offset, i * 110, tw, th))
                else:
                    g.trees.append(pygame.Rect(random.randint(WIDTH - 160, WIDTH - 130) + offset, i * 110, tw, th))
                    if i < 4:
                        g.trees.append(pygame.Rect(random.randint(0, 30) + offset, i * 110, tw, th))

        self.generated = True

    def update(self, keys, events):
        g = self.game
        if not self.generated:
            self.generate()

        # Esc = выход в меню
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    g.change_location("MENU")
                    return

        if g.player.rect.top <= 0:
            if g.room_index < 13:
                g.room_index += 1
                self.generated = False
                g.player.rect.bottom = HEIGHT - 20
        elif g.player.rect.bottom >= HEIGHT:
            if g.room_index > 10:
                g.room_index -= 1
                self.generated = False
                g.player.rect.top = 20

        if g.room_index == 13:
            if g.player.rect.right >= WIDTH:
                g.change_location("FOREST")
                g.forest_assets_generated = False
                g.player.rect.x = 80
            elif g.player.rect.left <= 0:
                g.change_location("BASE_INTERIOR")
                g.player.rect.right = WIDTH - 120
        
        if g.room_index == 10 and g.player.rect.colliderect(g.exit_building):
            g.change_location("PLAY")
            g.room_index = 0
            g.player.rect.center = (WIDTH // 2, 120)

        g.player.move(keys)

    def draw(self):
        g = self.game
        s = g.screen
        s.fill((15, 15, 25))
        
        # Vertical road markings
        for y in range(0, HEIGHT, 100):
            pygame.draw.rect(s, (0, 255, 255), (WIDTH // 2 - 2, y + 20, 4, 60))
        
        # Horizontal road markings (перекресток)
        if g.room_index == 13:
            for x in range(0, WIDTH, 100):
                if abs(x - WIDTH // 2) > 70:
                    pygame.draw.rect(s, (0, 255, 255), (x + 20, 120, 60, 4))
        
        # Sidewalks (обочины)
        side_w = 180
        if g.room_index in [10, 11, 12]:
            pygame.draw.rect(s, (50, 55, 70), (0, 0, side_w, HEIGHT))
            pygame.draw.rect(s, (50, 55, 70), (WIDTH - side_w, 0, side_w, HEIGHT))
        else:  # перекресток (13)
            pygame.draw.rect(s, (50, 55, 70), (0, 250, side_w, HEIGHT))
            pygame.draw.rect(s, (50, 55, 70), (WIDTH - side_w, 250, side_w, HEIGHT))
            # Sign
            sign = pygame.Rect(WIDTH // 2 - 230, 20, 460, 60)
            pygame.draw.rect(s, (40, 40, 40), sign)
            pygame.draw.rect(s, (255, 255, 255), sign, 2)
            s.blit(g.small_font.render("< ВОЕННАЯ БАЗА", True, (255, 255, 255)), (sign.left + 15, sign.centery - 10))
            s.blit(g.small_font.render("В ЛЕС >", True, (255, 255, 255)), (sign.right - 85, sign.centery - 10))

        # Items (предметы)
        for item in g.items:
            item.draw(s)

        # Buildings
        for b in g.buildings:
            pygame.draw.rect(s, (25, 25, 45), b)
            pygame.draw.rect(s, (180, 0, 255), b, 1)
            for wx in range(b.x + 15, b.right - 15, 30):
                for wy in range(b.y + 20, b.bottom - 20, 40):
                    pygame.draw.rect(s, (0, 220, 255), (wx, wy, 8, 12))
        
        # Exit building (ДУРКА - в комнате 10)
        if g.room_index == 10:
            pygame.draw.rect(s, (230, 230, 230), g.exit_building)
            pygame.draw.rect(s, (0, 0, 0), g.exit_building, 2)
            lbl = pygame.transform.rotate(g.font_durka.render("ДУРКА", True, (255, 0, 0)), 90)
            s.blit(lbl, (g.exit_building.x + 65, g.exit_building.centery - 40))

        # Trees
        for t in g.trees:
            s.blit(g.tree_image, t)

        g.player.draw(s)
        
        # Собираем предметы
        g.player.collect_items(g.items)
        
        # Удаляем собранные предметы
        g.items = [item for item in g.items if not item.collected]

    def draw_apple(self, pos):
        pygame.draw.line(self.game.screen, (101, 67, 33), (pos[0], pos[1]), (pos[0] + 3, pos[1] - 8), 2)
        pygame.draw.circle(self.game.screen, (220, 0, 0), pos, 5)

    def draw_bottle(self, pos):
        pygame.draw.rect(self.game.screen, (30, 100, 200), (pos[0], pos[1], 8, 12))
        pygame.draw.rect(self.game.screen, (30, 100, 200), (pos[0] + 2, pos[1] - 4, 4, 5))