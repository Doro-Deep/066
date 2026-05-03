import pygame
import os
import sys

CHINESE_FONT_PATHS = [
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
    "C:/Windows/Fonts/simsun.ttc",
    "C:/Windows/Fonts/simkai.ttf",
    "C:/Windows/Fonts/STKAITI.TTF",
    "C:/Windows/Fonts/STSONG.TTF",
    "C:/Windows/Fonts/msyhbd.ttc",
]

_cache = {}
_fallback_font = None

def _safe_path_exists(path):
    try:
        return os.path.exists(path)
    except:
        return False

def _init_fallback():
    global _fallback_font
    if _fallback_font is not None:
        return _fallback_font
    
    try:
        _fallback_font = pygame.font.Font(None, 20)
        return _fallback_font
    except:
        pass
    
    try:
        default_font = pygame.font.get_default_font()
        _fallback_font = pygame.font.Font(default_font, 20)
        return _fallback_font
    except:
        pass
    
    return None

def get_chinese_font(size):
    global _cache, _fallback_font
    
    _init_fallback()
    
    if size in _cache:
        font = _cache[size]
        if font is not None:
            return font
    
    for font_path in CHINESE_FONT_PATHS:
        if _safe_path_exists(font_path):
            try:
                font = pygame.font.Font(font_path, size)
                _cache[size] = font
                return font
            except:
                continue
    
    try:
        font = pygame.font.Font(None, size)
        _cache[size] = font
        return font
    except:
        pass
    
    try:
        default_font = pygame.font.get_default_font()
        font = pygame.font.Font(default_font, size)
        _cache[size] = font
        return font
    except:
        pass
    
    if _fallback_font is not None:
        _cache[size] = _fallback_font
        return _fallback_font
    
    _cache[size] = None
    return None

def get_font(size):
    font = get_chinese_font(size)
    if font is None:
        if _fallback_font is not None:
            return _fallback_font
    return font

def render_text_safe(font, text, antialias, color, background=None):
    if font is None:
        return None
    
    try:
        if background is not None:
            return font.render(text, antialias, color, background)
        else:
            return font.render(text, antialias, color)
    except:
        return None

def draw_text_safe(screen, font, text, x, y, color, antialias=True):
    text_surface = render_text_safe(font, text, antialias, color)
    if text_surface is not None:
        screen.blit(text_surface, (x, y))
    return text_surface

def draw_text_centered_safe(screen, font, text, center_x, y, color, antialias=True):
    text_surface = render_text_safe(font, text, antialias, color)
    if text_surface is not None:
        text_rect = text_surface.get_rect()
        screen.blit(text_surface, (center_x - text_rect.width // 2, y))
    return text_surface
