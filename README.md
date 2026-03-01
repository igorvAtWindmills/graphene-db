# graphene

Personal knowledge base — films, series, books, games, and the people behind them. Plain markdown files, no database.

Exists because keeping everything in your head doesn't scale, and existing tools (Letterboxd, Goodreads, etc.) don't talk to each other or let you write the way you actually think. This is just a folder of text files that does.

Built entirely by vibe coding — no upfront design, no architecture meetings, just prompting until it worked.

## Contents

| Category | Entries |
|----------|--------:|
| Movies   | 1304    |
| People   | 634     |
| Games    | 338     |
| TV       | 128     |
| Music    | 78      |
| Books    | 72      |
| Anime    | 51      |
| Manga    | 27      |
| **Total**| **2634**|

## Structure

```
graphene/
├── movies/     # individual films
├── tv/         # series and miniseries
├── books/      # novels, non-fiction
├── anime/      # films and series
├── manga/
├── games/
├── music/
└── people/     # directors, actors, composers, writers, editors
```

## Format

Each entry is a markdown file with YAML frontmatter and analytical prose — what a work does formally, not what happens in it. Cross-references use `[[wiki-links]]`.

```markdown
---
tags: [movie]
year: 1974
genre: [crime, drama]
---

# The Godfather Part II (1974)

[analytical prose]

## Director
## Key Cast
## Connections

---
[^1]: https://en.wikipedia.org/wiki/...
```

## Viewing

Works with any markdown reader. Designed for [Obsidian](https://obsidian.md) — links, graph view, and search all work out of the box.
