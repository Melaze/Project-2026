import pygame
from config import (
    WIDTH, HEIGHT,
    SPEED
)


class Item:
    """Предмет на карте"""
    def __init__(self, x, y, item_type="apple", size=20):
        self.x = x
        self.y = y
        self.item_type = item_type  # "apple", "bottle", "key", "battery"
        self.size = size
        self.collected = False
        self.rect = pygame.Rect(x - size//2, y - size//2, size, size)
        
        # Определяем цвет и свойства в зависимости от типа
        if item_type == "apple":
            self.color = (255, 0, 0)  # красный
            self.value = 1
        elif item_type == "bottle":
            self.color = (0, 100, 255)  # синий
            self.value = 2
        elif item_type == "key":
            self.color = (255, 215, 0)  # золото
            self.value = 10
        elif item_type == "battery":
            self.color = (100, 100, 100)  # серый
            self.value = 5
        else:
            self.color = (200, 200, 200)
            self.value = 1

    def draw(self, surface):
        if not self.collected:
            pygame.draw.circle(surface, self.color, (self.x, self.y), self.size // 2)
            # Добавляем контур
            pygame.draw.circle(surface, (255, 255, 255), (self.x, self.y), self.size // 2, 1)

    def update_position(self, x, y):
        self.x = x
        self.y = y
        self.rect.center = (x, y)


class Follower:
    """Персонаж-последователь, следующий за целью на расстоянии"""
    def __init__(self, x, y, size=30, color=(200, 100, 200), distance=90):
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.distance = distance

    def follow(self, target_x, target_y):
        """Следовать за целью на указанном расстоянии"""
        dx = self.x - target_x
        dy = self.y - target_y
        
        current_dist = (dx*dx + dy*dy) ** 0.5
        
        if current_dist > self.distance:
            ratio = self.distance / current_dist if current_dist > 0 else 0
            self.x = target_x + dx * ratio
            self.y = target_y + dy * ratio

    def draw(self, surface):
        x = self.x - self.size // 2
        y = self.y - self.size // 2
        pygame.draw.rect(surface, self.color, (x, y, self.size, self.size))


class Player:
    def __init__(self):
        self.image = pygame.image.load("images/player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (64, 96)) 
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        
        # Создаём 3 следующих персонажей
        self.followers = [
            Follower(self.rect.centerx - 90, self.rect.centery, distance=90),
            Follower(self.rect.centerx - 180, self.rect.centery, distance=90),
            Follower(self.rect.centerx - 270, self.rect.centery, distance=90),
        ]
        
        # Инвентарь
        self.inventory = {}  # {"apple": 5, "bottle": 2, ...}
        self.inventory_max = {"apple": 10, "bottle": 5, "key": 3, "battery": 5}
        self.interaction_radius = 50  # Расстояние для сбора предметов

    def move(self, keys):
        dx = (keys[pygame.K_d] - keys[pygame.K_a]) * SPEED
        dy = (keys[pygame.K_s] - keys[pygame.K_w]) * SPEED
        self.rect.x += dx
        self.rect.y += dy
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))
        
        # Обновляем следователей цепочкой
        if len(self.followers) > 0:
            self.followers[0].follow(self.rect.centerx, self.rect.centery)
        
        if len(self.followers) > 1:
            self.followers[1].follow(self.followers[0].x, self.followers[0].y)
        
        if len(self.followers) > 2:
            self.followers[2].follow(self.followers[1].x, self.followers[1].y)

    def draw(self, surface):
        # Рисуем следователей сначала (они за спиной)
        for follower in self.followers:
            follower.draw(surface)
        # Потом рисуем главного
        surface.blit(self.image, self.rect)
    
    def collect_items(self, items):
        """Собирает предметы в радиусе взаимодействия"""
        collected_count = {}
        
        for item in items:
            if not item.collected:
                dx = self.rect.centerx - item.x
                dy = self.rect.centery - item.y
                distance = (dx*dx + dy*dy) ** 0.5
                
                if distance < self.interaction_radius:
                    # Проверяем, есть ли место в инвентаре
                    max_count = self.inventory_max.get(item.item_type, 10)
                    current_count = self.inventory.get(item.item_type, 0)
                    
                    if current_count < max_count:
                        item.collected = True
                        self.inventory[item.item_type] = current_count + 1
                        collected_count[item.item_type] = collected_count.get(item.item_type, 0) + 1
        
        return collected_count
    
    def get_inventory_text(self):
        """Возвращает текстовое представление инвентаря"""
        if not self.inventory:
            return "Empty"
        
        items_text = []
        for item_type, count in sorted(self.inventory.items()):
            items_text.append(f"{item_type}: {count}")
        
        return " | ".join(items_text)
    
    def use_item(self, item_type):
        """Использует предмет из инвентаря"""
        if item_type in self.inventory and self.inventory[item_type] > 0:
            self.inventory[item_type] -= 1
            if self.inventory[item_type] == 0:
                del self.inventory[item_type]
            return True
        return False