# LED Gin Rummy

The gin rummy of Entex's Jackpot of 1980, made again for blind and sighted
players. You can play it entirely by ear. Sighted players get the pocket game
with its blue-green cards. Both play the same game by the same rules.

The extended games are full gin rummy, Oklahoma gin, straight gin and basic
rummy.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-gin-rummy/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays the gin rummy of Entex's Jackpot of 1980. Collect sets of three or
four cards of one rank, and runs of three or more in one suit. The other cards
are your unmatched cards. Pictures count 10 and an ace 1.

Press D to deal, then S to show your cards. They are in the places 10 to 1,
from left to right. The number key 0 is place 10. The upcard is at the right
end, in place 0.

If you want the upcard, press the number of a card you do not want, then C.
The two change places, and your card is thrown away. If you do not want it, D
draws a card from the stock into place 0 instead.

C without a number throws away the card in place 0. Two numbers and C change
two of your cards with each other, as often as you like. Delete clears what
you have pressed.

If your unmatched cards make 10 or less, you can knock. Press K. For each set
or run, press its numbers and then M. The first 0 is place 10, the second is
place 0. At last press the number of the card you throw away, and C. If all
cards are matched, that is gin.

If the dealer knocks, his cards are shown. Press S for yours, then meld with
numbers and M, and press C. The machine lays your other cards on his sets by
itself.

The lower hand wins the difference. Gin brings 25 more, and so does beating
the one who knocked. After 15 turns nobody wins. A game goes to 100 points.
The winner gets 100 more, 200 if the other has nothing, and each hand won is
worth 25.

| Key | What it does |
|---|---|
| D | Deal, or draw from the stock |
| S | Show your cards |
| 0 to 9 | Choose a place |
| C or Enter | Change, or discard |
| K | Knock |
| M | Meld the chosen cards |
| Delete | Clear entry |
| T | Total: hands and points |
| H | Your cards |
| U | The card in place 0 |
| V | What you have chosen |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.

### The extended games

- **Gin rummy:** against the computer
- **Gin rummy, two players:** for two people at one keyboard. Before each turn
  the cards are hidden, until that player presses Enter.
- **Oklahoma gin:** the first open card tells how much deadwood you may knock
  with
- **Straight gin:** no knocking, only gin
- **Basic rummy:** put melds on the table and be out first, with one to three
  computer players

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  play.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Points to win:** 50; 100; 150; 250. At first 100. A game ends when
  somebody has them.
- **Order of your cards:** by suit; by rank. At first by suit. How your hand
  is sorted.
- **Rummy opponents:** 1; 2; 3. At first 1. For basic rummy.
- **Practice:** Gin with advice; Find the melds.

## How to play the extended games

### Gin rummy

Collect sets of three or four cards of one rank, and runs of three or more in
one suit. The ace is low. The rest of your cards is deadwood: pictures count
10, an ace 1, and the others their number.

Both get ten cards. The first open card is offered to the player who did not
deal, then to the dealer. U takes it and P passes. After that, each turn
starts with D, a card from the stock, or U, the open card.

Then discard: go to a card with Left and Right Arrow and press Enter. You
cannot throw away the open card that you just took.

With 10 points of deadwood or less you can knock. Go to the card you want to
discard and press K. The game finds the best melds for both by itself. The
other player may lay cards off on your melds, but not if you have no deadwood,
which is gin.

The knocker wins the difference. Gin brings 25 more. If the other has the same
or less, that is an undercut, and brings the other 25 more. When two cards are
left in the stock, nobody wins.

A game goes to 100 points. The winner then gets 100 more, or 200 if the other
has nothing, and both get 25 for each hand they won.

In Oklahoma gin the first open card tells how much deadwood you may knock
with. If it is an ace, only gin counts. In straight gin only gin counts
always.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Up and Down Arrow | Go to another suit |
| D | Draw from the stock |
| U | Take the open card |
| P | Pass on the first open card |
| Enter or Space | Discard this card, or go on |
| K | Knock with this card as the discard |
| H | Your cards |
| V | Your deadwood |
| T | The open card, the stock, and what was taken |
| S | Score |
| L | What you can do now |

### Basic rummy

Be the first to get rid of all your cards. Two players get ten cards, three or
four players get seven.

Each turn starts with D, a card from the stock, or U, the open card. Then you
may put melds on the table: mark three or more cards with Space, and press M.
They must be a set of one rank, or a run in one suit. The ace is low.

O lays the card you are on off on any meld on the table, also one of another
player, if it fits.

Enter discards the card you are on and ends your turn. If you have no cards
left, you win the hand, and get the points of all cards the others still hold.
Pictures count 10, an ace 1.

When the stock is empty, the discards are turned over. After the second time
nobody wins the hand.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Up and Down Arrow | Go to another suit |
| D | Draw from the stock |
| U | Take the open card |
| Space | Mark a card |
| M | Meld the marked cards |
| O | Lay this card off on a meld |
| Enter | Discard this card, or go on |
| H | Your cards |
| T | The table |
| S | Score |
| L | What you can do now |

### Find the melds

You hear ten cards. Find the best sets and runs, add up the cards that are
left, type the number and press Enter. Then you hear the best way. Some cards
could be used in two ways, so look twice.

| Key | What it does |
|---|---|
| 0 to 9 | Type the deadwood |
| Enter | Answer |
| Delete | Clear |
| C | The cards again |

## Practice

Practice is in Options, when Game type is extended.

- **Gin with advice:** gin rummy, but V also tells the best melds and discard
- **Find the melds:** eight hands: how much deadwood is left?

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original gin rummy

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Choose a place. |
| A | Type the character that you chose. If you chose none: Change, or discard. |
| Right trigger | Change, or discard. |
| B | Clear entry. |
| X | Show your cards. |
| Y | Your cards. |
| Left bumper | Deal, or draw from the stock. |
| Right bumper | Meld the chosen cards. |
| Left trigger | Knock. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Total: hands and points; The card in place 0; What you have chosen. |

### Gin rummy

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| Directional pad or left stick, up and down | Go to another suit. |
| A | Discard this card, or go on. |
| B | Pass on the first open card. |
| X | Your cards. |
| Y | Your deadwood. |
| Left bumper | Draw from the stock. |
| Right bumper | Take the open card. |
| Left trigger | Knock with this card as the discard. |
| Right trigger | The open card, the stock, and what was taken. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Score; What you can do now. |

### Basic rummy

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| Directional pad or left stick, up and down | Go to another suit. |
| A | Discard this card, or go on. |
| B | The table. |
| X | Mark a card. |
| Y | Your cards. |
| Left bumper | Draw from the stock. |
| Right bumper | Take the open card. |
| Left trigger | Meld the marked cards. |
| Right trigger | Lay this card off on a meld. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Score; What you can do now. |

### Find the melds

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Type the deadwood. |
| A | Type the character that you chose. If you chose none: Answer. |
| Right trigger | Answer. |
| B | Clear. |
| X | The cards again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Gin Rummy`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDGinRummySetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `melds.py`: sets, runs, the best way to use a hand, and laying off
- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: its keys, words and sounds
- `game.py`: the rules of full gin and basic rummy, and the computer's play
- `tables.py`: their keys, words and sounds, and the drill
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `vfd.py`: the look of the pocket card games
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Gin Rummy is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Entex, and contains no part
of its programs, manuals, recordings or artwork.
