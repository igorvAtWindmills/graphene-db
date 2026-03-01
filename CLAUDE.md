# Knowledge Base — graphene

A personal knowledge base of markdown files organized by medium. Root: `/home/igorv/void/w/graphene/`

## Categories

```
graphene/
  movies/     — individual films
  tv/         — series and miniseries
  books/      — novels and literary non-fiction
  anime/      — films and series
  manga/      — individual works
  people/     — directors, actors, writers, composers
  games/
  music/
```

## Writing Style

- **Analytical and critical — never a plot summary.** Describe what the work does formally and why it matters.
- Dense, precise prose. 2–4 paragraphs for major works, 1–2 for minor ones.
- Mention specific formal achievements: cinematography, score, structure, performance, prose style.
- Connections must be thematically or formally motivated — not just genre-adjacent.
- `[[Double brackets]]` only for files that actually exist in the knowledge base. Plain text for everything else.
- Every entry ends with a Wikipedia footnote: `[^1]: https://en.wikipedia.org/wiki/...`

## File Formats

### Movie
```markdown
---
tags: [movie]
year: 2009
genre: [drama, thriller]
---

# About Elly (2009)

[analytical prose]

## Director
- Name — also [[Film Title]], Other Film (year)

## Connections
- [[Existing File]] — one sentence why
- [[Existing File]] — one sentence why

---
[^1]: https://en.wikipedia.org/wiki/...
```

### TV
```markdown
---
tags: [tv]
year: 2002
genre: [crime, drama]
network: HBO
seasons: 5
---

# The Wire (2002–2008)

[analytical prose]

## Creator / Director
## Key Cast
## Connections

---
[^1]: https://en.wikipedia.org/wiki/...
```

### Book
```markdown
---
tags: [book]
year: 1866
genre: [literary fiction, psychological]
author: Fyodor Dostoevsky
---

# Crime and Punishment (1866)

[analytical prose]

## Author
- Name — also [[Other Work]], Other Work

## Connections

---
[^1]: https://en.wikipedia.org/wiki/...
```

### Anime (film)
```markdown
---
tags: [anime]
year: 2001
genre: [fantasy, adventure]
studio: Studio Ghibli
type: film
director: Hayao Miyazaki
---
```

### Anime (series)
```markdown
---
tags: [anime]
year: 1995
genre: [mecha, psychological]
studio: Gainax
episodes: 26
status: completed
---
```

### Manga
```markdown
---
tags: [manga]
year: 1989
genre: [dark fantasy, action]
author: Kentaro Miura
volumes: 41
magazine: Young Animal
---
```

### Person
```markdown
---
tags: [person, director]
nationality: Norwegian
---

# Name

[2–3 sentences on who they are and why they matter]

## Directed / Written / Composed
- [[Film Title]] (year) — one line
- Other Film (year) — one line

## Key Collaborators
## Connections

---
[^1]: https://en.wikipedia.org/wiki/...
```

## How to Add Entries

1. Check if the file already exists before creating.
2. Write directly to the file — do not print first.
3. For connections, run `ls graphene/movies/ graphene/people/` to see what exists before linking.
4. Use targeted search for connections: `ls graphene/movies/ | grep -i "keyword"` rather than reading file contents.
5. When adding multiple entries, create them one by one and skip any that already exist.

## Fill Scripts

Bulk entries are created via Python scripts: `fill_movies_*.py`, `fill_tv_*.py`, etc.
Pattern:
```python
ROOT = Path("/home/igorv/void/w/graphene/movies")
def w(name, txt):
    p = ROOT / f"{name}.md"
    if p.exists(): print(f"  skip: {name}"); return
    p.write_text(txt); print(f"  created: {name}")
```
