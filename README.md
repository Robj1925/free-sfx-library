# Free SFX Library

One folder of free sound effects you can use anywhere, with no credit needed.
Every file here is CC0 1.0, public domain, or Unlicense. That means you can use it in YouTube videos,
games, apps, ads and client work, change it, and share it again, without asking anyone and without a credit line.

- **7,863 audio files**, about **2.07 GB** (1.93 GiB), about 59 hours of audio
- **13 sources**, each license checked in its own upstream repository
- **29 exact duplicates removed** (same SHA256 hash); the catalog notes where each one was found
- WAV, OGG, MP3, FLAC and M4A files, with the original folder names kept

**Browse and play every sound in your browser: https://robj1925.github.io/free-sfx-library/**

## Sources

| Source | Upstream | License | Files | Size | Good for | Folder |
|---|---|---|---|---|---|---|
| sfx-kit | https://github.com/wyzowl/sfx-kit | CC0 1.0 | 320 | 67.5 MB | Video edits: whooshes, hits, risers, UI, data count ups, logo stings | `sounds/sfx-kit/` |
| soundkit | https://github.com/soundza/soundkit | CC0 1.0 (audio) | 297 | 149.0 MB | Video and Remotion: transitions, hits, risers, UI clicks, plus 25 music beds | `sounds/soundkit/` |
| plinkfx | https://github.com/maximilianfeix/plinkfx | CC0 1.0 (sounds) | 2,192 | 93.0 MB | Games and apps: UI, coins, pickups, power ups, footsteps, 4 takes each in WAV and OGG | `sounds/plinkfx/` |
| kenney-interface-sounds | https://github.com/Calinou/kenney-interface-sounds | CC0 1.0 | 100 | 3.3 MB | Clicks, confirms, toggles, scratches | `sounds/kenney-interface-sounds/` |
| kenney-ui-audio | https://github.com/Calinou/kenney-ui-audio | CC0 1.0 | 51 | 2.4 MB | UI clicks, rollovers, switches | `sounds/kenney-ui-audio/` |
| barty-motion-graphics | https://github.com/Barty-Bart/motion-graphics | CC0 1.0 (sfx folder) | 109 | 2.4 MB | Motion graphics: whoosh, pop, click, tick, riser, impact, typing, room tone | `sounds/barty-motion-graphics/` |
| cc0-motion | Trimmed WAV versions of barty-motion-graphics sounds | CC0 1.0 | 9 | 0.6 MB | Ready to drop WAV hits, pops, whooshes for short videos | `sounds/cc0-motion/` |
| sound-cc0 | https://github.com/code4fukui/sound-cc0 | CC0 1.0 (README) and Unlicense (LICENSE) | 9 | 2.3 MB | Bells, party crackers, a switch, laughter | `sounds/sound-cc0/` |
| jinglescript-sfx | https://github.com/receptron/jinglescript (samples/sfx only) | CC0 1.0 | 29 | 2.1 MB | Foley: doors, dice, cards, footsteps, applause, page turns | `sounds/jinglescript-sfx/` |
| redeclipse-ambience | https://github.com/orgs/redeclipse/discussions/1347 | CC0 1.0 | 11 | 4.1 MB | Ambient beds: city, wind, water drops, eerie and alien worlds | `sounds/redeclipse-ambience/` |
| plopsnd | https://github.com/plopgrizzly/plopsnd | Unlicense (public domain) | 41 | 7.6 MB | Instrument notes and drum hits | `sounds/plopsnd/` |
| stargate-sample-pack | https://github.com/stargatedaw/stargate-sample-pack | CC0 1.0 | 344 | 269.8 MB | Music production: drums, loops, synth and guitar effects, found sounds | `sounds/stargate-sample-pack/` |
| lavender-cc0-sounds | https://github.com/lavenderdotpet/CC0-Public-Domain-Sounds | CC0 1.0 | 4,351 | 1,466.0 MB | Everything else: retro, sci fi, RPG, creatures, foley, Kenney packs, arcade, game voice lines, ambience | `sounds/lavender-cc0-sounds/` |

The license text of each source is in `licenses/<source>/`. Credit is optional everywhere, but the authors are
listed in [LICENSE-NOTES.md](LICENSE-NOTES.md) if you want to thank them.

## Use it from Claude Code

The `free-sfx` skill lets Claude Code search the library and download the sounds it picks, with no clone
(it fetches only the catalog and the files it needs). Install it:

```bash
mkdir -p ~/.claude/skills/free-sfx && cd ~/.claude/skills/free-sfx && \
curl -fsSLO https://raw.githubusercontent.com/Robj1925/free-sfx-library/main/skills/free-sfx/SKILL.md && \
curl -fsSLO https://raw.githubusercontent.com/Robj1925/free-sfx-library/main/skills/free-sfx/find_sound.py
```

Then ask Claude Code something like "add a fast whoosh on every cut in this video". The script also runs
on its own: `python3 find_sound.py search impact --max 2`, then `python3 find_sound.py get 1 --out ./sfx`.

## Find a sound

The quickest way is the web page above: search, filter by source, category and length, play, then download.
The page lives in `docs/`; after CATALOG.csv changes, run `python3 docs/build_index.py` to rebuild its index.


[CATALOG.csv](CATALOG.csv) has one row per file:

| Column | What it holds |
|---|---|
| path | File path in this repository |
| source | Source folder name |
| category | A guess from the folder name (for example whoosh, ui, impact, guns, ambience) |
| duration_s | Length in seconds |
| sample_rate | Sample rate in Hz |
| channels | 1 is mono, 2 is stereo |
| format | Audio codec |
| sha256 | File hash |
| duplicates_removed | Other copies of the same file that were left out |

Open it in any spreadsheet app, or filter it from a terminal:

```bash
grep -i whoosh CATALOG.csv | head
```

## Good starting points for video

- `sounds/sfx-kit/` and `sounds/soundkit/sfx/`: made for video edits (whooshes on cuts, risers into reveals, hits on titles)
- `sounds/soundkit/music-beds/`: 25 music beds that loop under a voice
- `sounds/barty-motion-graphics/` and `sounds/cc0-motion/`: small motion graphics kit
- `sounds/plinkfx/` and the Kenney folders: UI clicks, pops and dings for app demos
- `sounds/redeclipse-ambience/` and the ambience folders in `sounds/lavender-cc0-sounds/`: room tone and backgrounds

## What is not here

Nothing with a CC BY, CC BY SA or NC license, nothing from Mixkit or Pixabay, and nothing marked
"free for personal use". Those need a credit, block commercial use, or block sharing the files again.

## License

The sounds keep the dedication their authors gave them (see `licenses/` and LICENSE-NOTES.md).
The catalog, README and notes in this repository are released under CC0 1.0 ([LICENSE](LICENSE)).
