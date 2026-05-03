import pygame
import sys
import random
from config import *
from chinese_font import get_font
from player import Submarine
from enemies import Mine, Octopus
from items import Diver, Oxygen
from collision import check_all_collisions
from map import OceanMap
from score import ScoreSystem, HUD

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.font = get_font(36)
        
        self.running = True
        self.game_state = "start"
        
        self.ocean_map = OceanMap()
        self.score_system = ScoreSystem()
        self.hud = HUD()
        
        self.submarine = None
        self.mines = []
        self.octopuses = []
        self.divers = []
        self.oxygens = []
        
        self.mine_timer = 0
        self.octopus_timer = 0
        self.diver_timer = 0
        self.oxygen_timer = 0
        
        self.particles = []
    
    def create_particle(self, x, y, color, count=10):
        try:
            for _ in range(count):
                self.particles.append({
                    'x': float(x),
                    'y': float(y),
                    'vx': random.uniform(-3, 3),
                    'vy': random.uniform(-3, 3),
                    'life': 30,
                    'max_life': 30,
                    'color': color,
                    'size': float(random.randint(2, 6))
                })
        except:
            pass
    
    def update_particles(self):
        try:
            for particle in self.particles[:]:
                particle['x'] += particle['vx']
                particle['y'] += particle['vy']
                particle['life'] -= 1
                particle['size'] = max(1.0, particle['size'] - 0.1)
                
                if particle['life'] <= 0:
                    self.particles.remove(particle)
        except:
            pass
    
    def draw_particles(self, screen):
        try:
            for particle in self.particles:
                alpha = int((particle['life'] / particle['max_life']) * 255)
                size = int(particle['size'])
                pygame.draw.circle(
                    screen,
                    particle['color'],
                    (int(particle['x']), int(particle['y'])),
                    size
                )
        except:
            pass
    
    def spawn_enemies(self):
        try:
            difficulty = self.score_system.get_difficulty_multiplier()
            
            self.mine_timer += 1
            mine_rate = int(MINE_SPAWN_RATE / difficulty)
            if self.mine_timer >= mine_rate:
                self.mine_timer = 0
                self.mines.append(Mine())
            
            self.octopus_timer += 1
            octopus_rate = int(OCTOPUS_SPAWN_RATE / difficulty)
            if self.octopus_timer >= octopus_rate:
                self.octopus_timer = 0
                self.octopuses.append(Octopus())
        except:
            pass
    
    def spawn_items(self):
        try:
            self.diver_timer += 1
            if self.diver_timer >= DIVER_SPAWN_RATE:
                self.diver_timer = 0
                self.divers.append(Diver())
            
            self.oxygen_timer += 1
            if self.oxygen_timer >= OXYGEN_SPAWN_RATE:
                self.oxygen_timer = 0
                self.oxygens.append(Oxygen())
        except:
            pass
    
    def update_game_objects(self):
        try:
            keys = pygame.key.get_pressed()
            if self.submarine is not None:
                self.submarine.update(keys)
            
            for mine in self.mines[:]:
                mine.update()
                if mine.is_off_screen():
                    self.mines.remove(mine)
            
            for octopus in self.octopuses[:]:
                octopus.update(self.submarine)
                if octopus.is_off_screen():
                    self.octopuses.remove(octopus)
            
            for diver in self.divers[:]:
                diver.update()
                if diver.is_off_screen():
                    self.divers.remove(diver)
            
            for oxygen in self.oxygens[:]:
                oxygen.update()
                if oxygen.is_off_screen():
                    self.oxygens.remove(oxygen)
            
            self.ocean_map.update()
            self.score_system.update()
            self.update_particles()
        except Exception as e:
            pass
    
    def handle_collisions(self):
        try:
            if self.submarine is None:
                return
            
            enemy_hit, item_collected = check_all_collisions(
                self.submarine,
                self.mines,
                self.octopuses,
                self.divers,
                self.oxygens,
                self.score_system
            )
            
            if enemy_hit:
                self.create_particle(self.submarine.x, self.submarine.y, RED, 20)
            
            if item_collected:
                self.create_particle(self.submarine.x, self.submarine.y, GREEN, 15)
        except:
            pass
    
    def check_game_over(self):
        try:
            if self.submarine is not None and self.submarine.lives <= 0:
                self.game_state = "gameover"
                self.score_system.save_high_score()
        except:
            pass
    
    def reset_game(self):
        try:
            self.submarine = Submarine()
            self.mines = []
            self.octopuses = []
            self.divers = []
            self.oxygens = []
            self.particles = []
            
            self.mine_timer = 0
            self.octopus_timer = 0
            self.diver_timer = 0
            self.oxygen_timer = 0
            
            self.score_system.reset()
            self.game_state = "playing"
        except:
            pass
    
    def handle_events(self):
        try:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    
                    if self.game_state == "start":
                        if event.key == pygame.K_SPACE:
                            self.reset_game()
                    
                    elif self.game_state == "gameover":
                        if event.key == pygame.K_r:
                            self.reset_game()
        except:
            pass
    
    def draw(self):
        try:
            self.screen.fill(DEEP_BLUE)
            
            if self.game_state == "start":
                self.ocean_map.draw(self.screen)
                self.hud.draw_start_screen(self.screen)
            
            elif self.game_state == "playing":
                self.ocean_map.draw(self.screen)
                
                for diver in self.divers:
                    diver.draw(self.screen)
                for oxygen in self.oxygens:
                    oxygen.draw(self.screen)
                
                for mine in self.mines:
                    mine.draw(self.screen)
                for octopus in self.octopuses:
                    octopus.draw(self.screen)
                
                if self.submarine is not None:
                    self.submarine.draw(self.screen)
                
                self.draw_particles(self.screen)
                
                self.score_system.draw(self.screen, self.font)
                if self.submarine is not None:
                    self.hud.draw_oxygen_bar(self.screen, self.submarine.oxygen, SCREEN_WIDTH - 230, 50)
                    self.hud.draw_lives(self.screen, self.submarine.lives, SCREEN_WIDTH - 230, 100)
            
            elif self.game_state == "gameover":
                self.ocean_map.draw(self.screen)
                
                for diver in self.divers:
                    diver.draw(self.screen)
                for oxygen in self.oxygens:
                    oxygen.draw(self.screen)
                for mine in self.mines:
                    mine.draw(self.screen)
                for octopus in self.octopuses:
                    octopus.draw(self.screen)
                
                self.hud.draw_game_over(
                    self.screen,
                    self.score_system.score,
                    self.score_system.high_score,
                    self.score_system.rescues
                )
            
            pygame.display.flip()
        except:
            pass
    
    def run(self):
        while self.running:
            self.handle_events()
            
            if self.game_state == "playing":
                self.spawn_enemies()
                self.spawn_items()
                self.update_game_objects()
                self.handle_collisions()
                self.check_game_over()
            
            self.draw()
            
            try:
                self.clock.tick(FPS)
            except:
                pass
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
