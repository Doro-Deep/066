import pygame
from config import *

class ScoreSystem:
    def __init__(self):
        self.score = 0
        self.high_score = self.load_high_score()
        self.rescues = 0
        self.combo = 0
        self.combo_timer = 0
        self.level = 1
        self.difficulty_timer = 0
    
    def load_high_score(self):
        try:
            with open('high_score.txt', 'r') as f:
                return int(f.read())
        except:
            return 0
    
    def save_high_score(self):
        try:
            with open('high_score.txt', 'w') as f:
                f.write(str(self.high_score))
        except:
            pass
    
    def add_score(self, points):
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
    
    def add_rescue(self):
        self.rescues += 1
        self.combo += 1
        self.combo_timer = 120
        
        if self.combo >= 3:
            bonus = self.combo * 50
            self.add_score(bonus)
    
    def reset_combo(self):
        self.combo = 0
        self.combo_timer = 0
    
    def update(self):
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer <= 0:
                self.reset_combo()
        
        self.difficulty_timer += 1
        if self.difficulty_timer >= 600:
            self.difficulty_timer = 0
            self.level += 1
    
    def get_difficulty_multiplier(self):
        return 1.0 + (self.level - 1) * 0.2
    
    def draw(self, screen, font):
        score_text = font.render(f"分数: {self.score}", True, WHITE)
        screen.blit(score_text, (20, 20))
        
        high_score_text = font.render(f"最高分: {self.high_score}", True, YELLOW)
        screen.blit(high_score_text, (20, 55))
        
        level_text = font.render(f"难度: {self.level}", True, CYAN)
        screen.blit(level_text, (20, 90))
        
        rescue_text = font.render(f"救援: {self.rescues}", True, GREEN)
        screen.blit(rescue_text, (SCREEN_WIDTH - 150, 20))
        
        if self.combo > 1 and self.combo_timer > 0:
            combo_text = font.render(f"连击 x{self.combo}", True, YELLOW)
            screen.blit(combo_text, (SCREEN_WIDTH // 2 - 60, 20))
    
    def reset(self):
        self.score = 0
        self.rescues = 0
        self.combo = 0
        self.combo_timer = 0
        self.level = 1
        self.difficulty_timer = 0


class HUD:
    def __init__(self):
        pass
    
    def draw_oxygen_bar(self, screen, oxygen, x, y, width=200, height=20):
        bg_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(screen, DEEP_BLUE, bg_rect)
        pygame.draw.rect(screen, WHITE, bg_rect, 2)
        
        fill_width = int((oxygen / 100) * (width - 4))
        if fill_width > 0:
            fill_rect = pygame.Rect(x + 2, y + 2, fill_width, height - 4)
            if oxygen > 50:
                color = GREEN
            elif oxygen > 25:
                color = YELLOW
            else:
                color = RED
            pygame.draw.rect(screen, color, fill_rect)
        
        font = pygame.font.SysFont(None, 18)
        text = font.render(f"O2: {int(oxygen)}%", True, WHITE)
        screen.blit(text, (x + width // 2 - 30, y + 2))
    
    def draw_lives(self, screen, lives, x, y):
        font = pygame.font.SysFont(None, 30)
        text = font.render("生命: ", True, WHITE)
        screen.blit(text, (x, y))
        
        for i in range(LIVES):
            if i < lives:
                color = RED
            else:
                color = (50, 50, 50)
            pygame.draw.circle(screen, color, (x + 80 + i * 25, y + 10), 10)
    
    def draw_game_over(self, screen, score, high_score, rescues):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        font_large = pygame.font.SysFont(None, 72)
        font_medium = pygame.font.SysFont(None, 48)
        font_small = pygame.font.SysFont(None, 36)
        
        game_over_text = font_large.render("游戏结束", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 3))
        
        score_text = font_medium.render(f"最终分数: {score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, SCREEN_HEIGHT // 2))
        
        rescue_text = font_small.render(f"救援人数: {rescues}", True, GREEN)
        screen.blit(rescue_text, (SCREEN_WIDTH // 2 - rescue_text.get_width() // 2, SCREEN_HEIGHT // 2 + 50))
        
        high_score_text = font_small.render(f"最高分: {high_score}", True, YELLOW)
        screen.blit(high_score_text, (SCREEN_WIDTH // 2 - high_score_text.get_width() // 2, SCREEN_HEIGHT // 2 + 90))
        
        restart_text = font_small.render("按 R 重新开始 | 按 ESC 退出", True, WHITE)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT * 3 // 4))
    
    def draw_start_screen(self, screen):
        font_large = pygame.font.SysFont(None, 72)
        font_medium = pygame.font.SysFont(None, 48)
        font_small = pygame.font.SysFont(None, 32)
        
        title_text = font_large.render("深海潜艇救援队", True, CYAN)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 4))
        
        subtitle_text = font_medium.render("Deep Sea Submarine Rescue", True, BLUE)
        screen.blit(subtitle_text, (SCREEN_WIDTH // 2 - subtitle_text.get_width() // 2, SCREEN_HEIGHT // 4 + 80))
        
        instructions = [
            "使用 方向键 或 WASD 控制潜艇移动",
            "救援被困潜水员 获得分数",
            "收集氧气瓶 补充氧气",
            "躲避水雷 和 巨型章鱼",
            "连续救援 可获得连击奖励"
        ]
        
        for i, instruction in enumerate(instructions):
            text = font_small.render(instruction, True, WHITE)
            screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + i * 40))
        
        start_text = font_medium.render("按 空格键 开始游戏", True, YELLOW)
        screen.blit(start_text, (SCREEN_WIDTH // 2 - start_text.get_width() // 2, SCREEN_HEIGHT * 3 // 4))
