# Research

The game that Play starts is the gin rummy side of Entex's Jackpot of 1980,
whose full name was Electronic Jackpot: Gin Rummy and Black Jack. This says
what is known about it, how it was found, and what is a guess.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Entex-GinRummy)
- [Handheld Empire on Jackpot](https://handheldempire.com/game.jsp?game=637)
- Pagat on [gin rummy](https://www.pagat.com/rummy/ginrummy.html) and
  [rummy](https://www.pagat.com/rummy/rummy.html), for the extended games

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Display | eleven places: your cards 10 to 1, and place 0 for the upcard or the drawn card | manual |
| Keys | deal, display, draw, change, knock, meld, clear entry, total | manual |
| Turns | 15 for each side, then nobody wins | manual |
| Knock | with 10 or less; you name your own sets | manual |
| Lay off | done by the machine | manual |
| Bonuses | 25 for gin, 25 for an undercut; at 100 points 100 for the winner, 25 for each hand won, 100 for a shutout | manual |
| Totals | hands and points of dealer and player, then the difference | manual |

## Guesses and choices

- How the dealer plays. Here he takes your card only if it fits into a set or
  run, throws away what leaves the least, and knocks with 10 early and with
  less later.
- What happens if you knock with too much. The manual says that the hand goes
  on. Here your sets go back into your hand.
- All sounds. The manual only says when there are any.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The keys H, U and V, and the high score
- Enter does the same as deal, display or change, whichever is next

## The rules of the extended games

Gin follows Pagat, where bonuses differ from place to place. These are used
here: 25 for gin, 25 for an undercut, 100 for the game or 200 for a shutout,
and 25 for each hand. If both refuse the first open card, the player who did
not deal must draw from the stock. When two cards are left there, nobody wins.
In Oklahoma gin a spade does not count double. Basic rummy has no bonus for
going out at once, and the discards may be turned over twice.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
