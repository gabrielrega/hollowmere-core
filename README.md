# Hollowmere Core

The shared canon of the Hollowmere games: who lives there, what has happened, and how it looks, sounds and reads.

| Game | You are | Repository |
| --- | --- | --- |
| Curios | the shopkeeper, Aunt Wren's heir | [hollowmere-curios](https://github.com/gabrielrega/hollowmere-curios) |
| Guild | the master of the Adventurers' Guild, across the lane | [hollowmere-guild](https://github.com/gabrielrega/hollowmere-guild) |
| Tavern | the leader of the tavern's trio | [hollowmere-tavern](https://github.com/gabrielrega/hollowmere-tavern) |
| Almanac | the new writer of the village almanac | [hollowmere-almanac](https://github.com/gabrielrega/hollowmere-almanac) |

**Spoilers:** `lore/` gives away the endings.

## What is here

- [lore/world.md](lore/world.md): places, powers, the past, and the rules of the world
- [lore/people.md](lore/people.md): the seven peoples and everyone with a story
- [style/voice.md](style/voice.md): how Hollowmere talks
- [style/look-and-sound.md](style/look-and-sound.md): colour, type, 3D, icons, sound
- [OPEN.md](OPEN.md): contradictions between the games, waiting for a decision
- [canon.json](canon.json): the exact names, colours and tokens, for copying and for the checker
- [tools/check.py](tools/check.py): compares the games with `canon.json`

## How to use it

Each game is one page that runs on its own, so games **copy** from here and never load from here.

1. Read the lore and style pages before writing something new.
2. If a game adds a person, place or past event, add it here in the same piece of work.
3. Run the checker with the games cloned side by side:

```
python3 tools/check.py ..
```

It needs only Python 3. It fails on a new difference and lists the ones recorded under `known` in `canon.json`, which wait for a decision. A difference that is meant to stay goes under `variants`, with its reason. It compares names, colours and tokens; it cannot judge story or tone.

## License

Source-available, not open source: see [LICENSE.md](LICENSE.md). The terms are the PolyForm Noncommercial License 1.0.0 plus a condition against AI training, as in the games.
