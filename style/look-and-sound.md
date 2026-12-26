# Look and sound

Values are in `canon.json`. This page says how to use them.

## Colour

Dark green-black panels, parchment text, brass for anything worth touching. Rose is bad news, leaf is good news. Never tell good from bad by colour alone.

The **night** theme (Curios, Guild, Tavern) is the default. The **paper** theme (Almanac) is for a game that takes place on a page: ink on parchment, one red. A game may add up to four colours of its own if they carry meaning, as the Tavern's four feelings do.

**Muted text** is `#a9b5a6` in every night game. It began as the Tavern's; Curios and Guild had a darker `#a2ae9f`. The lighter one won because it reads slightly better on the panel (contrast 7.5 to 1 against 7.0) and one colour is simpler than two.

**The scrim** behind an overlay depends on blur: 60% dark where the scene behind is blurred (Curios, Guild), 72% where it is not (Tavern). Without blur, a lighter scrim lets the scene compete with the text.

## Type

- **IM Fell English SC** for signs, titles and prices
- **Alegreya Sans** for everything else
- **IM Fell English** (roman and italic) only for printed matter inside the world

## 3D

- three.js r128. `MeshStandardMaterial`, flat shading, roughness about 0.82, no textures from files.
- Everything is built from primitives in code. Wood, plaster and cobbles are drawn on a canvas.
- One small stage seen from above, like a doll's house: field of view 34, azimuth 0.6, elevation 0.66. The Almanac uses 30.
- Light tells the hour: warm lamps against a cool sky.
- People come from `makeCharacter`, the same function in all four games. A people is known by its **hat** first and its colours second. Regulars add a scarf in their own colour.
- **Small folk have two sizes.** Goblins are 0.72 and dwarves 0.82 of a person. In a scene with tables they are 0.78 and 0.86, because the furniture hides more of them. That reason is inferred from the scene; the Tavern's code does not state it.

## Interface

- Portrait phone first, one hand, scene above and sheet below.
- Touch targets of 44 px or more.
- Respect `prefers-reduced-motion`; keep a visible focus outline.
- In the night theme the title is a shop sign: "Hollowmere" large, the game's name under it.

## Icons

512 by 512 SVG, no text. One object from the game, large and faceted, over a plain colour split into facets that meet near the middle, usually with a pale disc behind.

| Game | Object | Ground |
| --- | --- | --- |
| Curios | elixir on a shelf | green `#1f3a32` |
| Guild | raven with a letter | brass `#e3b55e` |
| Tavern | tankard with a note | red `#a63f34` |
| Almanac | open book, half sun and half moon | blue `#2b4a63` |

A new game takes a ground colour of its own. Manifest background and theme are `#111919`.

## Sound

- Small and acoustic. Curios and Guild use short synthesised sounds (coin, bell, click); Tavern and Almanac use recordings.
- The village's instrument is the piano, joined by double bass and drums at the tavern.
- D minor is home: the Tavern's first tune and the Almanac's cues are in it.
- Recordings must be CC0 or CC BY, credited in the game, the README and the license.
- Every game works with sound off, and has a sound button in sight.
