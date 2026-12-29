"""The original Jackpot, checked against its manual."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from cards import cards
from classic import (ANSWER, CLOSED, DEALER, DONE, KNOCK, TURN, JackpotGin)
from gamemenu import THE_ORIGINAL

SAMPLE = "2C 3C 4C 5C 6C 8D 8C 8H 8S JS"         # from the manual


def dealt(mine=SAMPLE, up="7C", his="KS KH QD QC 9S 9H 5H 4D 2D AH"):
    game = JackpotGin(2)
    game.deal()
    hand = cards(mine)
    game.places = {**{10 - i: c for i, c in enumerate(hand)},
                   0: cards(up)[0]}
    game.his = set(cards(his))
    used = {*game.places.values(), *game.his}
    game.deck = [c for c in game.deck if c not in used]
    game.display()
    return game


def press(game, *numbers):
    for number in numbers:
        game.digit(number)


def test_the_deal():
    game = JackpotGin(1)
    game.deal()
    assert sorted(game.places) == [*range(11)] and len(game.his) == 10
    assert game.state == CLOSED
    game.digit(3)
    game.draw()
    assert game.picked == [] and not game.drawn


def test_gin_as_in_the_manual():
    game = dealt()
    game.knock()
    press(game, 0, 9, 8, 7, 6, 0)        # 0 is 10 first, then 0
    game.meld()
    assert game.melds == [frozenset(cards("2C 3C 4C 5C 6C 7C"))]
    press(game, 5, 4, 3, 2)
    game.meld()
    press(game, 1)
    game.change()                        # the jack goes
    assert game.state == DONE and game.you.points == 25 + 40 + 18 + 5 + 4 + 3
    assert game.you.hands == 1


def test_take_change_and_draw():
    game = dealt()
    press(game, 10 % 10, 9)              # change places 10 and 9
    game.change()
    assert game.places[10] == cards("3C")[0] and game.state == TURN
    press(game, 1)
    game.change()                        # the upcard takes the free place
    assert game.places[1] == cards("7C")[0] and 0 not in game.places
    assert game.state == DEALER and game.upcard == cards("JS")[0]
    game = dealt()
    game.draw()
    drawn = game.places[0]
    game.draw()                          # only once
    assert game.places[0] == drawn
    game.change()                        # nothing chosen: throw it away
    assert game.upcard == drawn


def test_a_knock_with_too_much_goes_on():
    game = dealt("2C 3C 4C KS KD QH JH 9D 8H 7S", "AH")
    game.knock()
    press(game, 0, 9, 8)
    game.meld()
    press(game, 7)
    game.change()
    assert game.state == DEALER and len(game.places) == 10
    assert cards("KS")[0] not in game.places.values()


def test_no_meld_is_refused():
    game = dealt()
    game.knock()
    press(game, 1, 2, 3)
    game.meld()
    assert ("no meld",) in game.events and len(game.places) == 11
    assert game.state == KNOCK


def test_undercut_and_layoff():
    game = dealt("2C 3C 4C 5S 5H 5D AH AD 9S 9H", "9D",
                 his="KS KH KD 6S 7S 8S 5C AC AS 6H")
    game.places[2] = cards("4H")[0]      # 2 to 4, fives, aces 2, 4, 9 9
    game.places[1] = cards("KC")[0]
    game.knock()
    press(game, 0, 9, 8)
    game.meld()
    press(game, 7, 6, 5)
    game.meld()
    game.places.pop(0)
    press(game, 1)
    game.change()
    # 6 unmatched points; his 5 of clubs and one ace go on the run
    assert game.laid >= set(cards("5C 6H")[:1])
    assert game.state == DONE


def knocked(mine):
    game = dealt(mine, "KS", his="2D 3D 4D 7S 7H 7C 9D 10D JD AS")
    game.his_melds = tuple(frozenset(cards(m)) for m in (
        "2D 3D 4D", "7S 7H 7C", "9D 10D JD"))
    game.his_left, game.state = 1, ANSWER
    game.places.pop(0)
    return game


def test_the_dealer_knocks():
    game = knocked("5D 6D 8D 2S 2H 2C 4C 4S KH 8C")
    press(game, 7, 6, 5)
    game.meld()
    game.change()
    assert game.laid == set(cards("5D 6D 8D"))
    assert game.dealer.points == 4 + 4 + 10 + 8 - 1
    game = knocked("5D 6D 8D 2S 2H 2C QD KD 3S 3H")
    game.places[2], game.places[1] = cards("7D QD")
    game.places[4], game.places[3] = cards("KD AC")
    press(game, 7, 6, 5)
    game.meld()
    game.change()                        # all but the ace can be laid off
    assert game.you.points == 25 and game.dealer.points == 0


def test_the_end_of_a_game():
    game = JackpotGin()
    game.you.points, game.you.hands = 97, 5
    game.dealer.points, game.dealer.hands = 70, 5
    game.score(game.you, 23, "knock")
    assert game.you.points == 370 and game.dealer.points == 195
    assert ("game over", "player", 175, False) in game.events
    game.deal()
    assert game.you.points == 0


def test_15_turns_are_a_tie():
    game = dealt("2C 4H 6S 8D 10C QH KS JD 9H 7S", "AC")
    ended = False
    for _ in range(20):
        game.change()
        while game.moving:
            game.update(0.1)
            game.his = set(cards("2S 4C 6D 8H 10S QC KH JC 9D 5S"))
        if game.state == DONE:
            ended = game.turn
            break
        game.display()
    assert ended == 15 and game.you.points == game.dealer.points == 0


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play(THE_ORIGINAL, 3)
    return app


def test_a_whole_game_by_ear(app):
    app.key(pygame.K_d)
    run_for(app, 1)
    assert "upcard" in app.spoken[-1] and "10, " not in app.spoken[-1]
    for _ in range(18):
        if app.game.state != CLOSED:
            break
        his = {c.name for c in app.game.his}
        app.key(pygame.K_s)
        run_for(app, 0.5)
        mine = {c.name for c in app.game.places.values()}
        told = app.spoken[-1]
        assert not [n for n in his - mine if n in told]
        app.draw()
        app.key(pygame.K_d)
        app.key(pygame.K_1)
        app.key(pygame.K_c)
        run_for(app, 3, 0.05)
    assert app.game.state in (DONE, ANSWER) and heard(app, "dealer_card")
    if app.game.state == ANSWER:
        app.key(pygame.K_c)
        run_for(app, 2)
    assert app.game.state == DONE and "Press D" in app.spoken[-1]
    app.key(pygame.K_t)
    app.draw()
    assert "hands" in app.spoken[-1]
