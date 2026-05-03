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

def get_chinese_font(size):
    if size in _cache:
        return _cache[size]
    
    for font_path in CHINESE_FONT_PATHS:
        if os.path.exists(font_path):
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
        try:
            font = pygame.font.SysFont("microsoftyahei, simhei, simsun", size)
            _cache[size] = font
            return font
        except:
            font = pygame.font.Font(pygame.font.get_default_font(), size)
            _cache[size] = font
            return font

def get_font(size):
    return get_chinese_font(size)
