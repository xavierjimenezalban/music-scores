# Music Scores & Compositions 🎼

Welcome to the personal archive of **Xavier Jiménez-Albán**. This repository serves as a digital library where I maintain high-quality engravings of classical masterpieces as well as my **original compositions**.

## 🚀 About this Project

All scores in this repository are engraved using **GNU LilyPond**, following a "music as code" philosophy to ensure precision, version control, and high-quality typographical output.

You will find content for various instruments, including:
* **Classical & Electric Guitar** (Fingerstyle, Classical, Contemporary)
* **Piano**
* And other solo instruments.

## 🎵 Scores

The whole collection can be browsed at **[xavierjimenezalban.github.io/music-scores](https://xavierjimenezalban.github.io/music-scores/)**.

<!-- catalog:start -->
| Composer | Work | Instrument | Key | Style | Difficulty | Type | Download |
|---|---|---|---|---|---|---|---|
| Johann Sebastian Bach | Suite No. 2 in B Minor, BWV 1067: VI. Menuet | Electric guitar | B minor | Baroque | Intermediate | Transcription | [View](https://xavierjimenezalban.github.io/music-scores/bach-js_bwv-1067_06-menuet_electric-guitar.pdf) · [PDF](https://github.com/xavierjimenezalban/music-scores/releases/latest/download/bach-js_bwv-1067_06-menuet_electric-guitar.pdf) · [MIDI](https://github.com/xavierjimenezalban/music-scores/releases/latest/download/bach-js_bwv-1067_06-menuet_electric-guitar.midi) |
<!-- catalog:end -->

## 📂 Directory Structure

Only the LilyPond source is versioned. The PDF and MIDI files are compiled from it and published on the [website](https://xavierjimenezalban.github.io/music-scores/) and in [Releases](https://github.com/xavierjimenezalban/music-scores/releases/latest).

The scores are organized as `composer / work / piece_instrument.ly`, so all the versions of a work stay together:

```text
├── scores/
│   └── bach-js/
│       └── bwv-1067/
│           └── 06-menuet_electric-guitar.ly
├── common/
│   └── style.ily             # Style shared by all the scores
├── scripts/
│   ├── catalog.py            # Generates the table above and the website
│   └── index.template.html   # Design of the website
├── Makefile
└── .github/workflows/        # Checks, compiles and publishes the scores
```

Names are lowercase, with hyphens and no accents:

* **Composer:** surname and initials (`bach-js`, `tarrega-f`). My original compositions go in `jimenez-alban-x`.
* **Work:** catalogue number (`bwv-1067`) or, if it has none, its title.
* **Piece:** two-digit movement number and title (`06-menuet`). If the work has a single piece, the name of the work.
* **Instrument:** after an underscore (`electric-guitar`, `piano`, `guitar-piano` for a duet).

The rest of the catalogue is read from the `\header` of each score:

```lilypond
\header {
  title = "Suite No. 2 in B Minor, BWV 1067: VI. Menuet"
  composer = "Johann Sebastian Bach"
  arranger = \transcribedBy             % or \arrangedBy; omitted in original works
  catalog-key = "B minor"
  catalog-style = "Baroque"
  catalog-difficulty = "Intermediate"   % Beginner, Intermediate or Advanced
  catalog-type = "Transcription"        % Original, Transcription, Arrangement or Edition
}
```

## ⚙️ Building

Requires GNU LilyPond 2.24, Make and Python 3:

```bash
make           # compile every score into build/
make catalog   # update the table of scores in this README
make check     # check names, data and catalogue
make dist      # compile and collect the PDF and MIDI files in dist/
make site      # compile and build the website in site/
make clean     # remove everything generated
```

Any LilyPond warning stops the build. Every push to `main` is checked, compiled and published on the website, and a version tag publishes the files in Releases:

```bash
git tag v2026.12
git push origin v2026.12
```

## 🛠 Tools Used

* GNU LilyPond: For text-based music notation.

* Frescobaldi / VS Code: For editing source files (.ly).

* Git: For version control.

Maintained by Xavier Jiménez-Albán
