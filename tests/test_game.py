"""Melds, full gin, basic rummy and their keys."""
import random

import pygame
import pytest
from helpers import make_app, run_for

from cardplay import BETWEEN
from cards import cards, new_deck
from game import DISCARD, DRAW, OFFER, Gin, Rules, Rummy
from main import App
from melds import (best, deadwood, defend, is_meld, lay_off, meld_text,
                   points)
from players import OVER


@pytest.mark.parametrize("hand, good", (
    ("AS 2S 3S", True), ("QS KS AS", False), ("KS AS 2S", False),
    ("5S 5H 5D", True), ("5S 5H", False), ("5S 6S 7H", False),
    ("10S JS QS KS", True), ("5S 5H 5D 5C", True), ("4S 5S 7S", False)))
def test_what_is_a_meld(hand, good):
    assert is_meld(cards(hand)) == good


@pytest.mark.parametrize("hand, left", (
    ("5S 6S 7S 7H 7D 8S 9S KD KH 2C", 36),      # the 7 has two uses
    ("4S 5S 6S 6H 6D 6C 7S 8S KD QH", 20),
    ("2S 3S 4S 4H 4D 5S 5H 5D 6S 9C", 20),
    ("AS 2H 3D 4C 5S 6H 7D 8C 9S JH", 55),
    ("AS 2S 3S 4S 5S 6S 7S 8S 9S 10S", 0)))
def test_the_best_way_to_meld(hand, left):
    assert deadwood(cards(hand)) == left


def test_best_against_trying_everything():
    from itertools import combinations
    dice = random.Random(4)

    def slow(hand):
        found = points(hand)
        for size in range(3, len(hand) + 1):
            for some in combinations(hand, size):
                if is_meld(some):
                    found = min(found, slow([c for c in hand
                                             if c not in some]))
        return found
    for _ in range(60):
        hand = [c for c in new_deck(dice) if c.rank < 6][:8]
        left, melds, rest = best(hand)
        assert left == slow(hand) == points(rest)
        assert sorted([c for m in melds for c in m] + [*rest]) == sorted(hand)


def test_lay_off():
    melds = [frozenset(cards("5S 6S 7S")), frozenset(cards("9S 9H 9D"))]
    assert lay_off(cards("8S 9C 3S 4S KH"), melds) == set(
        cards("8S 9C 3S 4S"))
    # better to give up the own meld of eights? No: keep it.
    left, own, gone, rest = defend(cards("8S 8H 8D KC 9C"), melds)
    assert left == 10 and len(own) == 1 and gone == set(cards("9C"))


def test_names_of_melds():
    assert meld_text(cards("7H 5H 6H")) == "5 to 7 of hearts"
    assert meld_text(cards("KH KS KD")) == "3 kings"


# ---- gin -----------------------------------------------------------------
def test_the_first_card_is_offered_to_both():
    game = Gin(seed=1, humans=(0, 1))
    first = 1 - game.dealer
    assert game.state == OFFER and game.actor == first
    game.skip()
    assert game.actor == game.dealer
    game.skip()
    assert game.actor == first and game.state == DRAW
    assert not game.take()               # must draw from the stock now
    assert game.draw() and game.state == DISCARD


def ready(mine, theirs, extra, rules=Rules()):
    game = Gin(rules, humans=(0, 1), seed=1)
    game.actor, game.state, game.took = 0, DISCARD, None
    game.hands = [cards(f"{mine} {extra}"), cards(theirs)]
    return game


GOOD = "AS 2S 3S 7H 7D 7C 10H JH QH"
BAD = "KS KD 9S 9D 4H 2C 5D 6S 8C JC"


def test_knock_gin_and_undercut():
    game = ready(f"{GOOD} 6D", BAD, "KH")
    assert game.discard(cards("KH")[0], knock=True)
    his = points(cards(BAD))             # the king fits on the hearts? No.
    assert game.scores == [his - 6, 0]
    game = ready(f"{GOOD} KH", BAD, "8D")
    game.discard(cards("8D")[0], knock=True)
    assert game.scores[0] == his + 25    # gin, and no layoff
    game = ready(f"{GOOD} 6D", "4S 5S 7S 8H 8D 8C 2H 3H 4H AD", "KH")
    game.discard(cards("KH")[0], knock=True)
    # 4 and 5 of spades and the 7 are laid off, the ace is left
    assert game.scores == [0, 6 - 1 + 25] and game.state == BETWEEN


def test_illegal_discards():
    game = ready(BAD, GOOD + " 6D", "KH")
    assert not game.discard(cards("KH")[0], knock=True)
    assert game.state == DISCARD and len(game.hands[0]) == 11
    game.took = cards("KH")[0]
    assert not game.discard(cards("KH")[0])
    assert not game.draw() and not game.take()


@pytest.mark.parametrize("up, limit", (("AH", 0), ("KH", 10), ("6D", 6)))
def test_oklahoma(up, limit):
    for seed in range(400):
        game = Gin(Rules(oklahoma=True), seed=seed)
        if game.up == cards(up)[0]:
            assert game.limit == limit
            return
    pytest.fail("the card never came")


def test_straight_gin():
    game = ready(f"{GOOD} AD", BAD, "KH", Rules(limit=0))
    assert not game.discard(cards("KH")[0], knock=True)


def test_the_stock_runs_out():
    game = ready(BAD, GOOD + " 6D", "KH")
    game.deck = game.deck[:2]
    game.discard(cards("KH")[0])
    assert game.state == BETWEEN and game.scores == [0, 0]


def test_the_end_of_a_game_and_a_shutout():
    game = ready(f"{GOOD} KH", BAD, "8D")
    game.scores[0] = 60
    game.discard(cards("8D")[0], knock=True)
    assert game.state == OVER
    assert game.final[0] == game.scores[0] + 200 + 25


@pytest.mark.parametrize("make", (
    lambda seed, level: Gin(seed=seed, level=level, humans=(), pace=0.01),
    lambda seed, level: Gin(Rules(oklahoma=True), seed=seed, level=level,
                            humans=(), pace=0.01),
    lambda seed, level: Rummy("ABC", (), seed, level, 0.01)))
@pytest.mark.parametrize("level", (0, 1, 2))
def test_whole_games_keep_all_cards(make, level):
    game = make(level + 3, level)
    hands = 0
    for _ in range(6000):
        if game.state == OVER or hands > 4:
            break
        if game.state == BETWEEN:
            hands += 1
            game.go_on()
        game.update(0.02)
        table = [c for h in (*game.hands, game.pile, game.deck,
                             *getattr(game, "melds", [])) for c in h]
        assert len(table) == 52 == len(set(table))
    assert game.round > 1 and sum(game.scores) > 0


def test_the_computer_does_not_look():
    for make in (Gin, Rummy):
        picks = set()
        for swap in range(4):
            game = make(seed=5, level=2, humans=(0,))
            hidden = game.hands[0] + game.deck
            random.Random(swap).shuffle(hidden)
            game.hands[0], game.deck = hidden[:10], hidden[10:]
            game.actor, game.state = 1, DISCARD
            game.hands[1].append(cards("KH")[0])
            game.hands[1] = [*dict.fromkeys(game.hands[1])]
            game.choose(1)
            picks.add(game.up)
        assert len(picks) == 1


# ---- basic rummy ---------------------------------------------------------
def test_rummy_moves():
    game = Rummy(humans=(0, 1), seed=2)
    game.actor = 0
    game.hands[0] = cards("5S 6S 7S 8S 9H 9D")
    game.hands[1] = cards("KH 3C")
    game.pile = cards("9C")
    game.take()
    assert not game.discard(cards("9C")[0])      # just taken
    assert not game.lay(set(cards("5S 6S 9H")))
    assert game.lay(set(cards("5S 6S 7S")))
    assert not game.add(cards("9H")[0])
    assert game.add(cards("8S")[0])
    assert game.lay(set(cards("9H 9D 9C")))
    assert game.state == BETWEEN and game.scores == [13, 0]


def test_rummy_turns_the_pile_over():
    game = Rummy(humans=(0, 1), seed=2)
    game.pile += game.deck
    game.deck, top = [], game.pile[-1]
    game.draw()
    assert game.pile == [top] and len(game.deck) == 52 - 20 - 2


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 4, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


@pytest.mark.parametrize("line", ("Gin rummy", "Oklahoma gin",
                                  "Basic rummy"))
def test_hidden_cards_are_never_told(app, line):
    app.start_play(line, 8)
    seen = set()                         # what lay open, or was mine
    for turn in range(60):
        g = app.game
        run_for(app, 3, 0.1)
        if g.state in (BETWEEN, OVER):
            break
        seen |= {c for c in (*g.pile, *g.hands[0])} | {
            c for m in getattr(g, "melds", []) for c in m} | (
                g.taken[1] if hasattr(g, "taken") else set())
        for key in "htslvr":
            app.key(ord(key))
        hidden = {c.name for c in (*g.hands[1], *g.deck)} - {
            c.name for c in seen}
        assert not [n for n in hidden if n in " ".join(app.spoken)]
        app.key(pygame.K_p)
        app.key(pygame.K_d)
        run_for(app, 0.4)
        app.key(pygame.K_RETURN)
        app.draw()
        seen |= set(g.hands[0])
    assert turn > 3


def test_two_players_hide_their_cards(app):
    app.start_play("Gin rummy, two players", 4)
    run_for(app, 1)
    first = app.game.actor
    assert app.now.covered == (first == 1)
    if app.now.covered:
        app.key(pygame.K_h)
        assert "hidden" in app.spoken[-1]
        app.key(pygame.K_RETURN)
    app.key(pygame.K_p)
    run_for(app, 1)
    assert app.now.covered and "Player" in app.spoken[-1]
    others = [c.name for c in app.game.hands[app.game.actor]]
    for key in "hvlr":
        app.key(ord(key))
        assert not [n for n in others if n in app.spoken[-1]
                    and n != app.game.up.name]
    app.draw()
    app.key(pygame.K_RETURN)
    assert not app.now.covered and "cards" in app.spoken[-1]


def test_the_drill(app):
    app.start_play("Find the melds", 2)
    while app.game.state != OVER:
        for digit in str(deadwood(app.game.hand)):
            app.key(ord(digit))
        app.key(pygame.K_RETURN)
    assert app.game.right == app.game.ROUNDS
