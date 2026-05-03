import pygame
import math
from config import *

class Submarine:
    def __init__(self):
        self.x = float(SCREEN_WIDTH // 4)
        self.y = float(SCREEN_HEIGHT // 2)
        self.width = SUBMARINE_SIZE
        self.height = SUBMARINE_SIZE * 0.6
        self.speed = SUBMARINE_SPEED
        self.angle = 0
        self.lives = LIVES
        self.invincible = 0
        self.oxygen = float(INITIAL_OXYGEN)
        self._last_oxygen_damage_frame = False
        
        self.image = self.create_submarine_image()
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))
    
    def create_submarine_image(self):
        surface = pygame.Surface((SUBMARINE_SIZE, SUBMARINE_SIZE * 0.8), pygame.SRCALPHA)
        center_x = SUBMARINE_SIZE // 2
        center_y = int(SUBMARINE_SIZE * 0.4)
        
        pygame.draw.ellipse(surface, BLUE, (5, center_y - 15, SUBMARINE_SIZE - 20, 30))
        
        pygame.draw.ellipse(surface, CYAN, (center_x - 8, center_y - 12, 16, 24))
        
        pygame.draw.rect(surface, BLUE, (SUBMARINE_SIZE - 20, center_y - 5, 20, 10))
        
        pygame.draw.polygon(surface, BLUE, [
            (SUBMARINE_SIZE - 15, center_y - 10),
            (SUBMARINE_SIZE, center_y - 20),
            (SUBMARINE_SIZE, center_y)
        ])
        pygame.draw.polygon(surface, BLUE, [
            (SUBMARINE_SIZE - 15, center_y + 10),
            (SUBMARINE_SIZE, center_y + 20),
            (SUBMARINE_SIZE, center_y)
        ])
        
        pygame.draw.rect(surface, DEEP_BLUE, (10, center_y + 10, SUBMARINE_SIZE - 30, 8))
        
        return surface
    
    def update(self, keys):
        dx = 0.0
        dy = 0.0
        
        try:
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy = -self.speed
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy = self.speed
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -self.speed
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = self.speed
        except (IndexError, TypeError):
            pass
        
        if dx != 0 and dy != 0:
            dx *= 0.707
            dy *= 0.707
        
        self.x += dx
        self.y += dy
        
        half_w = self.width // 2
        half_h = self.height // 2
        self.x = max(half_w, min(SCREEN_WIDTH - half_w, self.x))
        self.y = max(half_h, min(SCREEN_HEIGHT - half_h, self.y))
        
        if dx > 0.1:
            self.angle = 0
        elif dx < -0.1:
            self.angle = 180
        elif dy > 0.1:
            self.angle = 90
        elif dy < -0.1:
            self.angle = -90
        
        if self.invincible > 0:
            self.invincible -= 1
        
        self.oxygen -= OXYGEN_DECAY_RATE
        
        if self.oxygen <= 0:
            self.oxygen = 0
            if not self._last_oxygen_damage_frame:
                self.take_damage()
            self._last_oxygen_damage_frame = True
        else:
            self._last_oxygen_damage_frame = False
        
        try:
            self.rect.center = (int(self.x), int(self.y))
        except:
            pass
    
    def take_damage(self):
        if self.invincible <= 0:
            self.lives -= 1
            self.invincible = INVINCIBLE_TIME
            if self.lives > 0:
                self.oxygen = float(INITIAL_OXYGEN)
                self._last_oxygen_damage_frame = False
    
    def add_oxygen(self, amount):
        self.oxygen = min(100.0, self.oxygen + amount)
        self._last_oxygen_damage_frame = False
    
    def get_rect(self):
        try:
            return pygame.Rect(
                int(self.x - self.width // 2),
                int(self.y - self.height // 2),
                int(self.width),
                int(self.height)
            )
        except:
            return pygame.Rect(0, 0, 1, 1)
    
    def draw(self, screen):
        try:
            if self.invincible > 0 and self.invincible % 10 < 5:
                pass
            else:
                rotated_image = pygame.transform.rotate(self.image, self.angle)
                new_rect = rotated_image.get_rect(center=(int(self.x), int(self.y)))
                screen.blit(rotated_image, new_rect.topleft)
            
            oxygen_rect = pygame.Rect(int(self.x - 30), int(self.y - self.height // 2 - 15), 60, 8)
            pygame.draw.rect(screen, RED, oxygen_rect)
            oxygen_fill = int((self.oxygen / 100.0) * 60)
            pygame.draw.rect(screen, GREEN, (int(self.x - 30), int(self.y - self.height // 2 - 15), oxygen_fill, 8))
        except:
            pass
