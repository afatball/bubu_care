"""
占位图片生成脚本
Bubu Care (养布布) - 2D宠物养成游戏
"""

import pygame
import os
from constants import COLORS, PATHS


def generate_placeholder_images():
    """生成占位图片"""
    # 确保图片目录存在
    images_dir = PATHS['IMAGES_DIR']
    os.makedirs(images_dir, exist_ok=True)
    
    # 生成Bubu占位图片
    generate_bubu_placeholder()
    
    print("占位图片生成完成！")


def generate_bubu_placeholder():
    """生成Bubu占位图片"""
    size = (200, 200)
    surface = pygame.Surface(size)
    surface.fill((255, 255, 255))  # 白色背景
    
    # 绘制简单的熊形状
    center_x, center_y = 100, 100
    
    # 身体
    pygame.draw.circle(surface, COLORS['BUBU_BODY'], (center_x, center_y), 60)
    
    # 头部
    pygame.draw.circle(surface, COLORS['BUBU_BODY'], (center_x, center_y - 45), 40)
    
    # 耳朵
    pygame.draw.circle(surface, COLORS['BUBU_BODY'], (center_x - 28, center_y - 70), 16)
    pygame.draw.circle(surface, COLORS['BUBU_BODY'], (center_x + 28, center_y - 70), 16)
    
    # 眼睛
    pygame.draw.circle(surface, COLORS['BUBU_EYES'], (center_x - 12, center_y - 55), 6)
    pygame.draw.circle(surface, COLORS['BUBU_EYES'], (center_x + 12, center_y - 55), 6)
    
    # 鼻子
    pygame.draw.circle(surface, COLORS['BUBU_FACE'], (center_x, center_y - 40), 8)
    
    # 保存图片
    pygame.image.save(surface, os.path.join(PATHS['IMAGES_DIR'], 'bubu_placeholder.png'))
    print(f"生成Bubu占位图片: {os.path.join(PATHS['IMAGES_DIR'], 'bubu_placeholder.png')}")


if __name__ == "__main__":
    pygame.init()
    generate_placeholder_images()
    pygame.quit()