# Pashto Tapa — د پښتو ټپې ټولګه

An open dataset and tiny command-line tool for **tapa** (ټپه), the traditional
two-line Pashto folk poem sung for centuries across Afghanistan and Khyber
Pakhtunkhwa.

Pashto is spoken by more than 50 million people, yet very little of its oral
literature exists in a structured, machine-readable form. This project collects
traditional, anonymous folk tapas in a clean JSON dataset — with English
translations — so that learners, researchers, and developers can build apps,
study the language, and help preserve this heritage.

## What's inside

- `data/tapas.json` — the dataset. Each entry has the Pashto text, an English
  translation, and a theme (love, homeland, nature, …).
- `tapa.py` — a small Python tool with no dependencies. It prints a random
  tapa, lists all tapas, or filters by theme.

## Usage

```bash
python3 tapa.py            # print a random tapa
python3 tapa.py --all      # list every tapa
python3 tapa.py --theme love
```

## Example entry

```json
{
  "id": 1,
  "pashto": "که په میوند کې شهید نه شوې / خدایږو لالیه بې ننګۍ ته دې ساتینه",
  "translation": "If you are not martyred at Maiwand, by God, beloved, you will live in shame.",
  "theme": "homeland",
  "source": "Traditional folk tapa, attributed to Malalai of Maiwand (1880)"
}
```

## Roadmap

- Grow the dataset to 500+ tapas with translations
- Add transliteration for learners
- A simple web page to browse and search tapas
- Audio recordings of native speakers

## Contributing

Contributions are welcome — especially new tapas with translations. See
[CONTRIBUTING.md](CONTRIBUTING.md). Please only add traditional/anonymous
folk tapas or your own original work, not copyrighted poems by living authors.

## License

Code: MIT. Dataset: CC BY 4.0 — free to use with attribution.

Maintained by Mohammad Ghalib Sultani (Kabul, Afghanistan).
