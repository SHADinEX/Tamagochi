import pygame
import sys

pygame.init()

import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Тамагочи на Python")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
BG = (245, 247, 255)
BLUE = (109, 170, 255)
GREEN = (115, 214, 140)
YELLOW = (255, 221, 89)
RED = (255, 107, 107)
GRAY = (210, 214, 220)

font = pygame.font.SysFont("arial", 28)
small_font = pygame.font.SysFont("arial", 22)

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 60
        self.energy = 60
        self.happiness = 60
        self.health = 100

    def feed(self):
        self.hunger += 15
        if self.hunger > 100:
            self.hunger = 100
        self.happiness += 3
        if self.happiness > 100:
            self.happiness = 100

    def play(self):
        if self.energy >= 10:
            self.happiness += 12
            self.energy -= 10
            self.hunger -= 6
        self.limit_stats()

    def sleep(self):
        self.energy += 20
        self.hunger -= 5
        self.limit_stats()

    def update(self):
        self.hunger -= 0.05
        self.energy -= 0.04
        self.happiness -= 0.03

        if self.hunger < 20 or self.energy < 20:
            self.health -= 0.05
        else:
            self.health += 0.02

        self.limit_stats()

    def limit_stats(self):
        self.hunger = max(0, min(100, self.hunger))
        self.energy = max(0, min(100, self.energy))
        self.happiness = max(0, min(100, self.happiness))
        self.health = max(0, min(100, self.health))

    def get_mood(self):
        if self.health <= 20:
            return "Мне очень плохо..."
        if self.happiness >= 80:
            return "Я очень счастлив!"
        if self.energy < 25:
            return "Я устал..."
        if self.hunger < 25:
            return "Я голоден..."
        return "У меня всё хорошо!" 

class Button:
    def __init__(self, x, y, w, h, text, color):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=14)
        pygame.draw.rect(surface, BLACK, self.rect, 2, border_radius=14)
        text_surface = small_font.render(self.text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

def draw_bar(x, y, value, color, label):
    pygame.draw.rect(screen, GRAY, (x, y, 260, 24), border_radius=10)
    pygame.draw.rect(screen, color, (x, y, 260 * (value / 100), 24), border_radius=10)
    pygame.draw.rect(screen, BLACK, (x, y, 260, 24), 2, border_radius=10)

    label_surface = small_font.render(f"{label}: {int(value)}", True, BLACK)
    screen.blit(label_surface, (x, y - 28))
