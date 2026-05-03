import pygame
from config import *
from chinese_font import get_font, render_text_safe, draw_text_safe, draw_text_centered_safe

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
        try:
            draw_text_safe(screen, font, f"分数: {self.score}", 20, 20, WHITE)
            draw_text_safe(screen, font, f"最高分: {self.high_score}", 20, 55, YELLOW)
            draw_text_safe(screen, font, f"难度: {self.level}", 20, 90, CYAN)
            draw_text_safe(screen, font, f"救援: {self.rescues}", SCREEN_WIDTH - 150, 20, GREEN)
            
            if self.combo > 1 and self.combo_timer > 0:
                draw_text_centered_safe(screen, font, f"连击 x{self.combo}", SCREEN_WIDTH // 2, 20, YELLOW)
        except:
            pass
    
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
        try:
            bg_rect = pygame.Rect(x, y, width, height)
            pygame.draw.rect(screen, DEEP_BLUE, bg_rect)
            pygame.draw.rect(screen, WHITE, bg_rect, 2)
            
            fill_width = int((oxygen / 100.0) * (width - 4))
            if fill_width > 0:
                fill_rect = pygame.Rect(x + 2, y + 2, fill_width, height - 4)
                if oxygen > 50:
                    color = GREEN
                elif oxygen > 25:
                    color = YELLOW
                else:
                    color = RED
                pygame.draw.rect(screen, color, fill_rect)
            
            font = get_font(18)
            draw_text_centered_safe(screen, font, f"O2: {int(oxygen)}%", x + width // 2, y + 2, WHITE)
        except:
            pass
    
    def draw_lives(self, screen, lives, x, y):
        try:
            font = get_font(30)
            draw_text_safe(screen, font, "生命: ", x, y, WHITE)
            
            for i in range(LIVES):
                if i < lives:
                    color = RED
                else:
                    color = (50, 50, 50)
                pygame.draw.circle(screen, color, (x + 80 + i * 25, y + 10), 10)
        except:
            pass
    
    def draw_game_over(self, screen, score, high_score, rescues):
        try:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            font_large = get_font(72)
            font_medium = get_font(48)
            font_small = get_font(36)
            
            draw_text_centered_safe(screen, font_large, "游戏结束", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3, RED)
            draw_text_centered_safe(screen, font_medium, f"最终分数: {score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, WHITE)
            draw_text_centered_safe(screen, font_small, f"救援人数: {rescues}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50, GREEN)
            draw_text_centered_safe(screen, font_small, f"最高分: {high_score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 90, YELLOW)
            draw_text_centered_safe(screen, font_small, "按 R 重新开始 | 按 ESC 退出", SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4, WHITE)
        except:
            pass
    
    def draw_start_screen(self, screen):
        try:
            font_large = get_font(72)
            font_medium = get_font(48)
            font_small = get_font(32)
            
            draw_text_centered_safe(screen, font_large, "深海潜艇救援队", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4, CYAN)
            draw_text_centered_safe(screen, font_medium, "Deep Sea Submarine Rescue", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 80, BLUE)
            
            instructions = [
                "使用 方向键 或 WASD 控制潜艇移动",
                "救援被困潜水员 获得分数",
                "收集氧气瓶 补充氧气",
                "躲避水雷 和 巨型章鱼",
                "连续救援 可获得连击奖励"
            ]
            
            for i, instruction in enumerate(instructions):
                draw_text_centered_safe(screen, font_small, instruction, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 40, WHITE)
            
            draw_text_centered_safe(screen, font_medium, "按 空格键 开始游戏", SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4, YELLOW)
        except:
            pass
