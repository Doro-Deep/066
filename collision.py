import pygame
import math
from config import *

def check_rect_collision(obj1, obj2):
    rect1 = obj1.get_rect()
    rect2 = obj2.get_rect()
    return rect1.colliderect(rect2)

def check_circle_collision(obj1, obj2):
    dist = math.hypot(obj1.x - obj2.x, obj1.y - obj2.y)
    min_dist = (obj1.size + obj2.size) / 2
    return dist < min_dist

def check_collision(obj1, obj2):
    return check_circle_collision(obj1, obj2) and check_rect_collision(obj1, obj2)

def check_enemy_collisions(submarine, mines, octopuses):
    for mine in mines[:]:
        if check_collision(submarine, mine):
            submarine.take_damage()
            mines.remove(mine)
            return True
    
    for octopus in octopuses[:]:
        if check_collision(submarine, octopus):
            submarine.take_damage()
            octopuses.remove(octopus)
            return True
    
    return False

def check_item_collisions(submarine, divers, oxygens, score_system):
    rescued = 0
    
    for diver in divers[:]:
        if check_collision(submarine, diver):
            score_system.add_score(DIVER_RESCUE_SCORE)
            score_system.add_rescue()
            divers.remove(diver)
            rescued += 1
    
    for oxygen in oxygens[:]:
        if check_collision(submarine, oxygen):
            submarine.add_oxygen(OXYGEN_BOOST)
            oxygens.remove(oxygen)
    
    return rescued > 0

def check_all_collisions(submarine, mines, octopuses, divers, oxygens, score_system):
    enemy_hit = check_enemy_collisions(submarine, mines, octopuses)
    item_collected = check_item_collisions(submarine, divers, oxygens, score_system)
    return enemy_hit, item_collected
