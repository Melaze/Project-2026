import pygame
import random
import sys

from player import Player
from config import (
    PROJECT_NAME,
    WIDTH, HEIGHT,
    FPS,
)

# ЛОКАЦИИ
from locations.menu import Menu
from locations.play_rooms import PlayRooms
from locations.city import City
from locations.base_interior import BaseInterior
from locations.tech_room import TechRoom
from locations.forest import Forest
from locations.ufo import UFO
from locations.ufo_room_2 import UFORoom2
from locations.ufo_room_3 import UFORoom3
from locations.ufo_control import UFOControl
from locations.how_to import HowTo


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(PROJECT_NAME)
        self.clock = pygame.time.Clock()

        # ===== ШРИФТЫ =====
        self.font_durka = pygame.font.SysFont("Arial Bold", 35)
        self.small_font = pygame.font.SysFont("Arial Bold", 20)
        self.ui_font = pygame.font.SysFont("Arial", 28)
        self.big_font = pygame.font.SysFont("Arial Bold", 60)

        # ===== АССЕТЫ =====
        self.tree_image = pygame.image.load("images/tree.png").convert_alpha()
        self.tree_image = pygame.transform.scale(self.tree_image, (50, 50))

        # ===== ИГРОВЫЕ ОБЪЕКТЫ =====
        self.player = Player()

        # ===== ГЕЙМПЛЕЙНЫЕ ПЕРЕМЕННЫЕ =====
        self.room_index = 0
        self.next_door_type = random.choice(["top", "left", "right"])
        self.buildings = []
        self.trees = []
        self.forest_trees = []
        self.stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(50)]

        self.exit_building = pygame.Rect(0, HEIGHT - 220, 180, 220)
        
        # ===== ПРЕДМЕТЫ =====
        self.items = []  # Все предметы в текущей локации
        self.city_assets_generated = False
        self.forest_assets_generated = False

        # ===== ЛОКАЦИИ =====
        self.locations = {
            "MENU": Menu(self),
            "PLAY": PlayRooms(self),
            "CITY": City(self),
            "BASE_INTERIOR": BaseInterior(self),
            "TECH_ROOM": TechRoom(self),
            "FOREST": Forest(self),
            "UFO_INTERIOR": UFO(self),
            "UFO_ROOM_2": UFORoom2(self),
            "UFO_ROOM_3": UFORoom3(self),
            "UFO_CONTROL_ROOM": UFOControl(self),
            "HOW_TO": HowTo(self),
        }

        self.current_location = None
        self.change_location("MENU")

    # =========================================================
    # =============== МЕНЕДЖМЕНТ ЛОКАЦИЙ ======================
    # =========================================================

    def change_location(self, name: str):
        self.current_location = self.locations[name]
        self.current_location.enter()

    # =========================================================
    # ================== ГЕНЕРАЦИЯ ============================
    # =========================================================

    def generate_city_buildings(self, is_deep: bool):
        self.buildings.clear()
        self.trees.clear()

        for i in range(6):
            if i % 2 == 0:
                side_x = random.randint(WIDTH - 160, WIDTH - 130)
                if not (is_deep and i < 3):
                    self.buildings.append(pygame.Rect(side_x, i * 110, 130, 90))
                    if not is_deep or i > 3:
                        self.buildings.append(
                            pygame.Rect(random.randint(0, 30), i * 110, 130, 90)
                        )
            else:
                tw, th = 50, 50
                offset = (130 - tw) // 2

                if is_deep:
                    if i > 2:
                        self.trees.append(
                            pygame.Rect(random.randint(WIDTH - 160, WIDTH - 130) + offset, i * 110, tw, th)
                        )
                        self.trees.append(
                            pygame.Rect(random.randint(0, 30) + offset, i * 110, tw, th)
                        )
                else:
                    self.trees.append(
                        pygame.Rect(random.randint(WIDTH - 160, WIDTH - 130) + offset, i * 110, tw, th)
                    )
                    if i < 4:
                        self.trees.append(
                            pygame.Rect(random.randint(0, 30) + offset, i * 110, tw, th)
                        )

    def generate_forest_trees(self):
        self.forest_trees.clear()
        ufo_rect = pygame.Rect(WIDTH - 220, 70, 200, 400)

        for row in range(5):
            for col in range(7):
                tree = pygame.Rect(50 + col * 110, 50 + row * 110, 50, 50)
                if not tree.colliderect(ufo_rect):
                    self.forest_trees.append(tree)

    def generate_items(self, item_types, count=15, exclude_rect=None):
        """Генерирует предметы на карте
        
        Args:
            item_types: список типов предметов ["apple", "bottle", "key", "battery"]
            count: количество предметов
            exclude_rect: pygame.Rect - прямоугольник, где НЕ спавнить предметы
        """
        self.items = []
        from player import Item
        
        attempts = 0
        max_attempts = count * 5
        
        while len(self.items) < count and attempts < max_attempts:
            x = random.randint(50, WIDTH - 50)
            y = random.randint(50, HEIGHT - 50)
            
            # Проверяем, что предмет не в исключённой зоне
            if exclude_rect and pygame.Rect(x-10, y-10, 20, 20).colliderect(exclude_rect):
                attempts += 1
                continue
            
            # Проверяем, что предметы не слишком близко друг к другу
            too_close = False
            for item in self.items:
                dx = item.x - x
                dy = item.y - y
                if (dx*dx + dy*dy) ** 0.5 < 40:
                    too_close = True
                    break
            
            if not too_close:
                item_type = random.choice(item_types)
                self.items.append(Item(x, y, item_type))
            
            attempts += 1

    # =========================================================
    # ==================== MAIN LOOP ==========================
    # =========================================================

    def run(self):
        while True:
            keys = pygame.key.get_pressed()
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # глобальный reset
            if keys[pygame.K_r]:
                self.__init__()
                continue

            # обновление и отрисовка текущей локации
            self.current_location.update(keys, events)
            self.current_location.draw()
            # отрисовать HUD (подсказки)
            self.draw_hud()

            pygame.display.flip()
            self.clock.tick(FPS)

    def draw_hud(self):
        s = self.screen
        hints = [
            "WASD / Arrows: Move",
            "R: Reset",
            "Enter/Space: Start",
            "Esc/Backspace: Back/Quit",
        ]

        padding = 10
        line_h = 22
        x = padding
        y = HEIGHT - (len(hints) * line_h) - padding

        for i, h in enumerate(hints):
            txt = self.small_font.render(h, True, (200, 200, 200))
            s.blit(txt, (x, y + i * line_h))

        # текущая локация в правом верхнем углу (не показываем технические имена)
        loc_name = type(self.current_location).__name__ if self.current_location else ""
        if loc_name != "PlayRooms":
            loc_txt = self.ui_font.render(loc_name, True, (180, 180, 180))
            s.blit(loc_txt, (WIDTH - loc_txt.get_width() - padding, padding))
        
        # Инвентарь в правом нижнем углу
        inv_text = self.player.get_inventory_text()
        inv_txt = self.small_font.render(f"Inventory: {inv_text}", True, (150, 200, 255))
        s.blit(inv_txt, (WIDTH - inv_txt.get_width() - padding, HEIGHT - inv_txt.get_height() - padding))