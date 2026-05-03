import pygame
import random
import math
from config import *

class Diver:
    def __init__(self, x=None, y=None):
        if x is None:
            x = SCREEN_WIDTH + DIVER_SIZE
        if y is None:
            y = random.randint(DIVER_SIZE, SCREEN_HEIGHT - DIVER_SIZE)
        
        self.x = x
        self.y = y
        self.size = DIVER_SIZE
        self.speed = DIVER_SPEED
        self.timer = 0
        self.rescued = False
        self.float_offset = 0
        
        self.image = self.create_diver_image()
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
    def create_diver_image(self):
        surface = pygame.Surface((DIVER_SIZE, DIVER_SIZE * 1.5), pygame.SRCALPHA)
        center_x = DIVER_SIZE // 2
        center_y = int(DIVER_SIZE * 0.5)
        
        pygame.draw.ellipse(surface, (255, 220, 180), (center_x - 6, center_y - 8, 12, 12))
        
        pygame.draw.rect(surface, (50, 50, 200), (center_x - 8, center_y + 2, 16, 20))
        
        pygame.draw.ellipse(surface, (200, 200, 255), (center_x - 8, center_y - 10, 16, 16))
        pygame.draw.ellipse(surface, (150, 150, 200), (center_x - 6, center_y - 8, 12, 12))
        
        pygame.draw.rect(surface, (100, 100, 100), (center_x + 6, center_y, 6, 15))
        
        pygame.draw.rect(surface, (50, 50, 200), (center_x - 8, center_y + 22, 6, 15))
        pygame.draw.rect(surface, (50, 50, 200), (center_x + 2, center_y + 22, 6, 15))
        
        pygame.draw.rect(surface, (80, 80, 80), (center_x - 10, center_y + 32, 10, 8))
        pygame.draw.rect(surface, (80, 80, 80), (center_x, center_y + 32, 10, 8))
        
        pygame.draw.rect(surface, (255, 220, 180), (center_x - 15, center_y + 5, 8, 5))
        pygame.draw.rect(surface, (255, 220, 180), (center_x + 7, center_y + 5, 8, 5))
        
        return surface
    
    def update(self):
        self.x -= self.speed
        self.timer += 1
        
        self.float_offset = math.sin(self.timer * 0.05) * 3
        
        self.rect.center = (self.x, self.y + self.float_offset)
    
    def is_off_screen(self):
        return self.x < -self.size
    
    def get_rect(self):
        return pygame.Rect(
            self.x - self.size // 2,
            self.y - self.size // 2,
            self.size,
            self.size
        )
    
    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y + self.float_offset))
        
        if self.timer % 120 < 60:
            pygame.draw.circle(screen, CYAN, (int(self.x - 10), int(self.y + self.float_offset - 15)), 4)
            pygame.draw.circle(screen, CYAN, (int(self.x - 5), int(self.y + self.float_offset - 25)), 3)


class Oxygen:
    def __init__(self, x=None, y=None):
        if x is None:
            x = SCREEN_WIDTH + OXYGEN_SIZE
        if y is None:
            y = random.randint(OXYGEN_SIZE, SCREEN_HEIGHT - OXYGEN_SIZE)
        
        self.x = x
        self.y = y
        self.size = OXYGEN_SIZE
        self.speed = OXYGEN_SPEED
        self.timer = 0
        self.collected = False
        self.float_offset = 0
        
        self.image = self.create_oxygen_image()
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
    def create_oxygen_image(self):
        surface = pygame.Surface((OXYGEN_SIZE, OXYGEN_SIZE * 1.5), pygame.SRCALPHA)
        center_x = OXYGEN_SIZE // 2
        center_y = int(OXYGEN_SIZE * 0.7)
        
        pygame.draw.rect(surface, (200, 200, 200), (center_x - 5, center_y - 25, 10, 8))
        pygame.draw.rect(surface, (150, 150, 150), (center_x - 8, center_y - 18, 16, 3))
        
        pygame.draw.ellipse(surface, GREEN, (center_x - 10, center_y - 15, 20, 40))
        
        pygame.draw.ellipse(surface, (0, 100, 0), (center_x - 8, center_y - 12, 16, 5))
        
        font = pygame.font.SysFont(None, 14)
        text = font.render("O2", True, WHITE)
        text_rect = text.get_rect(center=(center_x, center_y + 5))
        surface.blit(text, text_rect)
        
        return surface
    
    def update(self):
        self.x -= self.speed
        self.timer += 1
        
        self.float_offset = math.sin(self.timer * 0.08) * 2
        
        self.rect.center = (self.x, self.y + self.float_offset)
    
    def is_off_screen(self):
        return self.x < -self.size
    
    def get_rect(self):
        return pygame.Rect(
            self.x - self.size // 2,
            self.y - self.size // 2,
            self.size,
            self.size
        )
    
    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y + self.float_offset))
        
        if self.timer % 40 < 20:
            pygame.draw.circle(screen, (200, 255, 200), (int(self.x + 8), int(self.y + self.float_offset - 10)), 2)
