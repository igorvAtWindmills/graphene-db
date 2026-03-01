# Graphene Vault — Building Protocol

## Purpose
Build an Obsidian knowledge graph where every node (film, show, game, album, person) serves as a **discovery bridge** to previously unknown works. The primary question the graph should answer: *"What do I watch / listen to / play next?"*

---

## Folder Structure
```
movies/    — films and TV shows
people/    — directors, actors, composers, cinematographers, writers, musicians, game directors
games/     — video games
music/     — albums
```

---

## Frontmatter Fields

### Films and TV shows
```yaml
---
tags: [movie | tv-show]
year: YYYY           # or YYYY-YYYY for multi-year / ongoing
genre: [...]
language: Danish     # only if non-English
awards: [...]
# TV-only:
seasons: N
network: HBO
---
```

### Games
```yaml
---
tags: [game]
year: YYYY
genre: [...]
developer: Studio Name
platform: [PC, Switch, PS5, ...]
---
```

### Albums
```yaml
---
tags: [album]
year: YYYY
genre: [...]
artist: Artist Name
---
```

### People
```yaml
---
tags: [person, director | actor | composer | musician | ...]
nationality: ...
---
```

---

## Signal Rules — What to Include

**Include:**
- Directors, cinematographers, composers, key writers, editors — anyone whose name is a reliable quality signal
- Actors who are strong bridge nodes: appear across very different genres or worlds, consistently work with auteurs
- Producers who are themselves quality signals (A24, Plan B — not Warner Bros. or Sony)
- Studios only when the studio name IS the discovery signal (A24, Neon, Mubi originals)

**Exclude:**
- Supporting cast who don't bridge to discoveries
- Studio notes for major distributors — too low-signal
- Filmography padding — every entry in a note must lead somewhere
- Roles or credits that don't serve the graph

The test: *if this node were removed from the graph, would a viewer miss a meaningful path to an undiscovered work?* If no, cut it.

---

## Wikilinks
- Use `[[Name]]` for every node that has or should have its own note
- Unresolved wikilinks (no note yet) are intentional — they mark **potential future additions**
- Every note should link outward to at least 2–3 other nodes
- Prefer linking to the person over the work when the person is the stronger bridge

---

## Citation Rule

**Every discrete factual claim must be cited with a numbered footnote linking to its source.**

This includes:
- Specific dates (recording dates, release years, founding years)
- Personnel (who composed what, who directed what, who is in the band)
- Awards and nominations
- Production facts (developer, publisher, producer, label)
- Any claim that is not self-evident from the subject's name

**Omit rather than guess.** If a fact cannot be sourced, remove it from the note.

### Format

Inline: `Some claim.[^1]` or `Some claim.[^1][^2]` for multiple sources on one fact.

Footer (at end of note):
```
---
[^1]: https://en.wikipedia.org/wiki/A_Love_Supreme
[^2]: https://www.imdb.com/title/tt12345678/
```

### Preferred sources (in order)
1. Official sites, press releases, label pages
2. Wikipedia (specific article URL, not just the homepage)
3. IMDb, Metacritic, Letterboxd, AllMusic, Discogs
4. Major press (Pitchfork, The Guardian, The A.V. Club, Rolling Stone)
5. General news with direct coverage of the claim

### Reuse
Same URL may be reused across footnotes with the same number. If a footnote supports multiple claims, note that at the footer.

---

## Workflow

1. Identify the subject and its strongest bridge connections
2. Research using web search; collect source URLs alongside facts
3. Write the note, adding `[^N]` inline as facts are stated
4. Add the `---` separator and all `[^N]: url` entries at the bottom
5. Wikilink every node that merits its own note
6. Update `graphene-md/` by re-running `convert_vault.py`
