import pygame
import random
from config import *

class OceanMap:
    def __init__(self):
        self.scroll_offset = 0
        self.bubbles = self.create_bubbles(20)
        self.seaweed = self.create_seaweed(15)
        self.rocks = self.create_rocks(10)
        self.light_rays = self.create_light_rays(5)
    
    def create_bubbles(self, count):
        bubbles = []
        for _ in range(count):
            bubbles.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'y': random.randint(0, SCREEN_HEIGHT),
                'size': random.randint(2, 8),
                'speed': random.uniform(0.5, 2),
                'offset': random.uniform(0, 2 * 3.14159)
            })
        return bubbles
    
    def create_seaweed(self, count):
        seaweed = []
        for _ in range(count):
            segments = random.randint(4, 8)
            seaweed.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'segments': segments,
                'base_height': random.randint(60, 120),
                'wave_offset': random.uniform(0, 2 * 3.14159),
                'color': (
                    random.randint(20, 60),
                    random.randint(100, 180),
                    random.randint(30, 70)
                )
            })
        return seaweed
    
    def create_rocks(self, count):
        rocks = []
        for _ in range(count):
            rocks.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'y': SCREEN_HEIGHT - random.randint(10, 40),
                'size': random.randint(20, 50),
                'color': (
                    random.randint(60, 100),
                    random.randint(60, 100),
                    random.randint(70, 120)
                )
            })
        return rocks
    
    def create_light_rays(self, count):
        rays = []
        for _ in range(count):
            rays.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'width': random.randint(20, 60),
                'alpha': random.uniform(30, 80),
                'speed': random.uniform(0.1, 0.3)
            })
        return rays
    
    def update(self):
        self.scroll_offset += BACKGROUND_SCROLL_SPEED
        if self.scroll_offset >= 100:
            self.scroll_offset = 0
        
        import math
        for bubble in self.bubbles:
            bubble['y'] -= bubble['speed']
            bubble['x'] += math.sin(bubble['offset'] + bubble['y'] * 0.02) * 0.5
            
            if bubble['y'] < -20:
                bubble['y'] = SCREEN_HEIGHT + 20
                bubble['x'] = random.randint(0, SCREEN_WIDTH)
                bubble['size'] = random.randint(2, 8)
        
        for ray in self.light_rays:
            ray['x'] -= ray['speed']
            if ray['x'] < -ray['width']:
                ray['x'] = SCREEN_WIDTH + ray['width']
    
    def draw(self, screen):
        for y in range(SCREEN_HEIGHT):
            depth_factor = y / SCREEN_HEIGHT
            blue = int(20 - depth_factor * 10)
            green = int(50 - depth_factor * 30)
            red = int(10 + depth_factor * 5)
            pygame.draw.line(screen, (red, green, blue), (0, y), (SCREEN_WIDTH, y))
        
        for ray in self.light_rays:
            surface = pygame.Surface((ray['width'], SCREEN_HEIGHT), pygame.SRCALPHA)
            alpha = int(ray['alpha'])
            for y in range(SCREEN_HEIGHT):
                fade_alpha = max(0, alpha - int(y * 0.3))
                width_factor = 1 + y * 0.002
                pygame.draw.line(
                    surface,
                    (255, 255, 200, fade_alpha),
                    (int(ray['width'] * (1 - width_factor) / 2), y),
                    (int(ray['width'] * (1 + width_factor) / 2), y),
                    1
                )
            screen.blit(surface, (int(ray['x']), 0))
        
        for rock in self.rocks:
            pygame.draw.ellipse(
                screen,
                rock['color'],
                (
                    int(rock['x'] - self.scroll_offset) % (SCREEN_WIDTH + 100) - 50,
                    int(rock['y']),
                    int(rock['size']),
                    int(rock['size'] * 0.6)
                )
            )
        
        import math
        for weed in self.seaweed:
            base_x = (weed['x'] - self.scroll_offset * 0.5) % (SCREEN_WIDTH + 100) - 50
            base_y = SCREEN_HEIGHT
            segment_height = weed['base_height'] / weed['segments']
            
            points = [(int(base_x), int(base_y))]
            for i in range(weed['segments']):
                wave = math.sin(weed['wave_offset'] + self.scroll_offset * 0.05 + i * 0.5) * 10
                y = base_y - (i + 1) * segment_height
                x = base_x + wave
                points.append((int(x), int(y)))
            
            pygame.draw.lines(screen, weed['color'], False, points, 4)
            
            if weed['segments'] > 2:
                end_x, end_y = points[-1]
                pygame.draw.circle(screen, (weed['color'][0] + 30, weed['color'][1] + 30, weed['color'][2]), (int(end_x), int(end_y)), 5)
        
        for bubble in self.bubbles:
            x = int(bubble['x'])
            y = int(bubble['y'])
            size = int(bubble['size'])
            
            pygame.draw.circle(screen, (150, 200, 255), (x, y), size, 1)
            pygame.draw.circle(screen, (200, 230, 255, 100), (x, y), size - 1)
            pygame.draw.circle(screen, (255, 255, 255, 200), (x - size // 3, y - size // 3), size // 4)
