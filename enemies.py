import pygame
import random
import math
from config import *

class Mine:
    def __init__(self, x=None, y=None):
        if x is None:
            x = SCREEN_WIDTH + MINE_SIZE
        if y is None:
            y = random.randint(MINE_SIZE, SCREEN_HEIGHT - MINE_SIZE)
        
        self.x = x
        self.y = y
        self.size = MINE_SIZE
        self.speed = MINE_SPEED + random.uniform(0, 1)
        self.timer = 0
        
        self.image = self.create_mine_image()
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
    def create_mine_image(self):
        surface = pygame.Surface((MINE_SIZE, MINE_SIZE), pygame.SRCALPHA)
        center_x = MINE_SIZE // 2
        center_y = MINE_SIZE // 2
        
        pygame.draw.circle(surface, DEEP_BLUE, (center_x, center_y), MINE_SIZE // 2 - 2)
        pygame.draw.circle(surface, (30, 30, 30), (center_x, center_y), MINE_SIZE // 2 - 4)
        
        for i in range(8):
            angle = (i * 45) * math.pi / 180
            px = center_x + int(math.cos(angle) * (MINE_SIZE // 2 - 5))
            py = center_y + int(math.sin(angle) * (MINE_SIZE // 2 - 5))
            pygame.draw.circle(surface, RED, (px, py), 4)
        
        pygame.draw.circle(surface, YELLOW, (center_x, center_y - 8), 6)
        
        return surface
    
    def update(self):
        self.x -= self.speed
        self.timer += 1
        self.rect.center = (self.x, self.y)
    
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
        screen.blit(self.image, self.rect.topleft)
        
        light_color = YELLOW if self.timer % 60 < 30 else RED
        pygame.draw.circle(screen, light_color, (int(self.x), int(self.y - 8)), 6)


class Octopus:
    def __init__(self, x=None, y=None):
        if x is None:
            x = SCREEN_WIDTH + OCTOPUS_SIZE
        if y is None:
            y = random.randint(OCTOPUS_SIZE, SCREEN_HEIGHT - OCTOPUS_SIZE)
        
        self.x = x
        self.y = y
        self.size = OCTOPUS_SIZE
        self.speed = OCTOPUS_SPEED
        self.timer = 0
        self.target_y = y
        self.attacking = False
        self.attack_timer = 0
        
        self.image = self.create_octopus_image()
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
    def create_octopus_image(self):
        surface = pygame.Surface((OCTOPUS_SIZE, OCTOPUS_SIZE * 1.2), pygame.SRCALPHA)
        center_x = OCTOPUS_SIZE // 2
        center_y = OCTOPUS_SIZE // 2
        
        pygame.draw.ellipse(surface, PURPLE, (center_x - 25, center_y - 20, 50, 40))
        
        pygame.draw.ellipse(surface, WHITE, (center_x - 12, center_y - 10, 10, 12))
        pygame.draw.ellipse(surface, WHITE, (center_x + 2, center_y - 10, 10, 12))
        pygame.draw.circle(surface, BLACK, (center_x - 8, center_y - 6), 4)
        pygame.draw.circle(surface, BLACK, (center_x + 6, center_y - 6), 4)
        
        for i in range(6):
            start_x = center_x - 20 + i * 8
            start_y = center_y + 15
            
            points = [
                (start_x, start_y),
                (start_x - 5, start_y + 20),
                (start_x + 3, start_y + 35),
                (start_x - 8, start_y + 45)
            ]
            
            pygame.draw.lines(surface, PURPLE, False, points, 8)
            
            pygame.draw.circle(surface, (180, 100, 180), (start_x - 5, start_y + 20), 4)
            pygame.draw.circle(surface, (180, 100, 180), (start_x - 8, start_y + 45), 4)
        
        return surface
    
    def update(self, submarine=None):
        self.x -= self.speed
        self.timer += 1
        
        if submarine:
            dist = math.hypot(submarine.x - self.x, submarine.y - self.y)
            
            if dist < OCTOPUS_ATTACK_RANGE * 2 and self.x > submarine.x:
                if submarine.y > self.y + 5:
                    self.y += self.speed * 1.5
                elif submarine.y < self.y - 5:
                    self.y -= self.speed * 1.5
        else:
            if self.timer % 60 == 0:
                self.target_y = random.randint(self.size, SCREEN_HEIGHT - self.size)
            
            if self.y < self.target_y - 5:
                self.y += self.speed * 0.5
            elif self.y > self.target_y + 5:
                self.y -= self.speed * 0.5
        
        self.y = max(self.size // 2, min(SCREEN_HEIGHT - self.size // 2, self.y))
        self.rect.center = (self.x, self.y)
    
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
        screen.blit(self.image, self.rect.topleft)
