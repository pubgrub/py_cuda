import pygame
import sys
import numpy as np

width = 1000
height = 1000
n = 100

steps = 100000

x = np.zeros(n)
y = np.zeros(n)
vx = np.zeros(n)
vy = np.zeros(n)

for i in range(n):
    x[i] = np.random.uniform(0, width)
    y[i] = np.random.uniform(0, height)
    vx[i] = np.random.uniform(-100, 100)
    vy[i] = np.random.uniform(-100, 100)
radius = 10

pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Bouncing Balls")
clock = pygame.time.Clock()

running = True
while running:

    dt = clock.tick(60) / 1000
    print(dt)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for i in range(n):
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt
        if x[i] < radius:
            x[i] = radius
            vx[i] = -vx[i]
        if x[i] > width - radius:
            x[i] = width - radius
            vx[i] = -vx[i]
        if y[i] < radius:
            y[i] = radius
            vy[i] = -vy[i]
        if y[i] > height - radius:
            y[i] = height - radius
            vy[i] = -vy[i]
    
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            dist = np.sqrt(dx * dx + dy * dy)
            if dist < 2 * radius:
                x[i] -= dx / dist * (2 * radius - dist) / 2
                y[i] -= dy / dist * (2 * radius - dist) / 2
                vx[i], vx[j] = vx[j], vx[i]
                vy[i], vy[j] = vy[j], vy[i]

    screen.fill((83, 139, 34))
    for i in range(n):
        pygame.draw.circle(screen, (255, 0, 0), (int(x[i]), int(y[i])), radius)
    pygame.display.flip()
pygame.quit()
sys.exit()

