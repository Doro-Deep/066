import pygame
import math
from config import *

class Submarine:
    def __init__(self):
        self.x = SCREEN_WIDTH // 4
        self.y = SCREEN_HEIGHT // 2
        self.width = SUBMARINE_SIZE
        self.height = SUBMARINE_SIZE * 0.6
        self.speed = SUBMARINE_SPEED
        self.angle = 0
        self.lives = LIVES
        self.invincible = 0
        self.oxygen = INITIAL_OXYGEN
        
        self.image = self.create_submarine_image()
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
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
        dx = 0
        dy = 0
        
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = self.speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = self.speed
        
        if dx != 0 and dy != 0:
            dx *= 0.707
            dy *= 0.707
        
        self.x += dx
        self.y += dy
        
        self.x = max(self.width // 2, min(SCREEN_WIDTH - self.width // 2, self.x))
        self.y = max(self.height // 2, min(SCREEN_HEIGHT - self.height // 2, self.y))
        
        if dx > 0:
            self.angle = 0
        elif dx < 0:
            self.angle = 180
        elif dy > 0:
            self.angle = 90
        elif dy < 0:
            self.angle = -90
        
        if self.invincible > 0:
            self.invincible -= 1
        
        self.oxygen -= OXYGEN_DECAY_RATE
        if self.oxygen < 0:
            self.oxygen = 0
            self.take_damage()
        
        self.rect.center = (self.x, self.y)
    
    def take_damage(self):
        if self.invincible <= 0:
            self.lives -= 1
            self.invincible = INVINCIBLE_TIME
            if self.lives > 0:
                self.oxygen = INITIAL_OXYGEN
    
    def add_oxygen(self, amount):
        self.oxygen = min(100, self.oxygen + amount)
    
    def get_rect(self):
        return pygame.Rect(
            self.x - self.width // 2,
            self.y - self.height // 2,
            self.width,
            self.height
        )
    
    def draw(self, screen):
        if self.invincible > 0 and self.invincible % 10 < 5:
            pass
        else:
            rotated_image = pygame.transform.rotate(self.image, self.angle)
            new_rect = rotated_image.get_rect(center=self.rect.center)
            screen.blit(rotated_image, new_rect.topleft)
        
        oxygen_rect = pygame.Rect(self.x - 30, self.y - self.height // 2 - 15, 60, 8)
        pygame.draw.rect(screen, RED, oxygen_rect)
        oxygen_fill = int((self.oxygen / 100) * 60)
        pygame.draw.rect(screen, GREEN, (self.x - 30, self.y - self.height // 2 - 15, oxygen_fill, 8))
