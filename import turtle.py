import math
import random
import sys
import pygame

# Инициализация
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Голубое озеро — Пейзаж")
clock = pygame.time.Clock()


# Функция для плавного градиента
def draw_gradient(surface, top_color, bottom_color, rect):
  x, y, w, h = rect
  for i in range(h):
    ratio = i / h
    r = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
    g = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
    b = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
    pygame.draw.line(surface, (r, g, b), (x, y + i), (x + w, y + i))


# Функция рисования ели
def draw_pine_tree(surface, x, y, scale):
  # Ствол
  trunk_w = int(6 * scale)
  trunk_h = int(15 * scale)
  pygame.draw.rect(
      surface, (45, 30, 20), (x - trunk_w // 2, y - trunk_h, trunk_w, trunk_h)
  )

  # Ярусы хвои
  colors = [(18, 55, 45), (24, 70, 56), (30, 85, 68)]
  for i in range(3):
    tier_y = y - trunk_h - int(i * 18 * scale)
    w = int((40 - i * 8) * scale)
    h = int(28 * scale)
    points = [(x, tier_y - h), (x - w // 2, tier_y), (x + w // 2, tier_y)]
    pygame.draw.polygon(surface, colors[i], points)


# Генерация облаков и звезд/бликов
clouds = [[random.randint(0, WIDTH), random.randint(40, 160), random.uniform(0.2, 0.5)] for _ in range(5)]
trees = [(random.randint(20, WIDTH - 20), 335, random.uniform(0.7, 1.3)) for _ in range(28)]
trees.sort(key=lambda t: t[2])  # Сортировка по размеру для глубины

time_step = 0

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()

  time_step += 0.03

  # 1. Градиентное небо (от глубокого синего к теплому предзакатному)
  draw_gradient(screen, (45, 110, 185), (180, 225, 245), (0, 0, WIDTH, 330))

  # 2. Мягкое солнце с ореолом
  sun_pos = (680, 130)
  for radius, alpha in [(75, 30), (55, 60), (38, 255)]:
    sun_surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(
        sun_surf, (255, 245, 200, alpha), (radius, radius), radius
    )
    screen.blit(sun_surf, (sun_pos[0] - radius, sun_pos[1] - radius))

  # 3. Плывущие облака
  for cloud in clouds:
    cloud[0] += cloud[2]
    if cloud[0] > WIDTH + 100:
      cloud[0] = -100
    cx, cy = int(cloud[0]), int(cloud[1])
    pygame.draw.ellipse(screen, (240, 248, 255), (cx, cy, 90, 30))
    pygame.draw.ellipse(screen, (240, 248, 255), (cx + 20, cy - 12, 60, 30))

  # 4. Дальние горы и заснеженные вершины
  mountains = [
      ([(0, 330), (160, 150), (350, 330)], (85, 110, 140), [(160, 150), (125, 190), (160, 180), (195, 190)]),
      ([(220, 330), (450, 110), (700, 330)], (70, 95, 125), [(450, 110), (400, 160), (440, 150), (465, 165), (500, 155)]),
      ([(550, 330), (760, 170), (950, 330)], (90, 115, 145), [(760, 170), (725, 205), (760, 195), (795, 205)]),
  ]
  for pts, color, snow in mountains:
    pygame.draw.polygon(screen, color, pts)
    pygame.draw.polygon(screen, (245, 250, 255), snow)

  # 5. Вода (градиент голубого озера)
  draw_gradient(screen, (30, 155, 215), (10, 85, 145), (0, 330, WIDTH, HEIGHT - 330))

  # 6. Отражение гор в озере (полупрозрачное)
  refl_surf = pygame.Surface((WIDTH, 270), pygame.SRCALPHA)
  pygame.draw.polygon(refl_surf, (60, 90, 120, 90), [(220, 0), (450, 180), (700, 0)])
  pygame.draw.polygon(refl_surf, (75, 105, 135, 80), [(0, 0), (160, 140), (350, 0)])
  screen.blit(refl_surf, (0, 330))

  # 7. Береговая линия и лес на дальнем берегу
  pygame.draw.rect(screen, (35, 75, 50), (0, 326, WIDTH, 8))
  for tx, ty, tscale in trees:
    draw_pine_tree(screen, tx, ty, tscale)

  # 8. Анимированные блики и рябь на воде
  for i in range(18):
    wave_y = 350 + i * 13
    wave_w = 40 + i * 6
    offset = math.sin(time_step + i * 0.7) * 20
    wx = (i * 97 + int(offset)) % (WIDTH - 100) + 30
    alpha = max(40, 180 - i * 7)

    wave_surf = pygame.Surface((wave_w, 3), pygame.SRCALPHA)
    wave_surf.fill((200, 245, 255, alpha))
    screen.blit(wave_surf, (wx, wave_y))

  # 9. Передний план (темный силуэт берега и травы для глубины)
  pygame.draw.polygon(screen, (15, 35, 25), [(0, HEIGHT), (0, 520), (180, 560), (320, HEIGHT)])
  pygame.draw.polygon(screen, (15, 35, 25), [(WIDTH, HEIGHT), (WIDTH, 500), (720, 550), (580, HEIGHT)])

  pygame.display.flip()
  clock.tick(60)
