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

## About tapa

A **tapa** (also called *landai* or *misrai*) is the best-known form of
Pashto folk poetry. Each tapa has two lines: the first of 9 syllables,
the second of 13. The poet is unknown — tapas belong to the people, and
very often a woman addresses a man in them.

Tapas picture every side of Pashtun life: love and separation, homeland
and bravery, the village spring (*gudar*) at late afternoon, poverty and
travel. The most famous example is Malalai's tapa from the Battle of
Maiwand (1880).

Most tapas in this dataset were collected from the book
«لنډۍ، مصرۍ، ټپۍ» (*Landai, Misrai, Tapai*) by Raz Mohammad Noorzai
Paktiawal (2016), with the source recorded on each entry. English
translations are being added gradually; entries without one have an
empty `translation` field, and translation contributions are welcome.

## Roadmap

- Grow the dataset to 1,000+ tapas and translate them all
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
