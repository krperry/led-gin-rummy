"""Draws LED Gin Rummy: the pocket game, and a table with cards of light."""
import pygame

from cards import card, in_order
from device import CYAN
from panel import BLACK, RED, WHITE, YELLOW
from vfd import Pocket


class Board(Pocket):
    CASE, TRIM = (34, 36, 62), (150, 160, 230)

    def rummy(self, surface, others, up, stock, melds, mine, at,
              marked) -> None:
        wide = 1080 // len(others)
        for i, (name, cards, now) in enumerate(others):
            x = 60 + i * wide
            self.text(surface, name, (x + wide // 2, 150), 22,
                      YELLOW if now else WHITE)
            self.row(surface, (x + 10, 168, wide - 20, 96), cards,
                     wide=66, high=96)
        y = 296
        self.card(surface, (80, y, 92, 130), None if stock else up, False,
                  key=pygame.K_d)
        self.text(surface, f"STOCK {stock}", (126, y + 150), 20)
        if up:
            self.card(surface, (196, y, 92, 130), up, key=pygame.K_u)
        self.text(surface, "OPEN", (242, y + 150), 20)
        for i, meld in enumerate(melds[:15]):
            box = (330 + i % 5 * 160, y - 12 + i // 5 * 58, 150, 54)
            self.row(surface, box, in_order(meld, True), wide=40, high=54)
        self.row(surface, (70, 530, 1060, 140), mine, at, marked, 94, 140)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (44, 46, 84), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for i, short in enumerate(("7H", "8H", "9H")):
        one = card(short)
        x = 170 + i * 250
        board.segments(big, x, 250, str(one.rank), 160, (RED, CYAN)[i % 2])
        board.pip(big, one.suit, (x + 84, 790), 80, (RED, CYAN)[i % 2])
