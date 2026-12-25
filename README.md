# D4S - test av ny nettside

Klikkbar prototype av et designforslag for Design4Sport (d4s.no). Dette er ikke den offisielle nettsiden.

- 52 sider i én fil, `index.html`, uten rammeverk
- Bildene ligger i `img/`
- Skjemaet sender ingenting
- Siden er merket `noindex`, så søkemotorer skal ikke ta den med
- Felt merket `[Sven bekrefter]` er ikke avklart

## Se siden

Last ned repoet og åpne `index.html` i nettleseren.

## Endre innhold

Tekst og design ligger i `kilde/`. Bygg på nytt slik:

    cd kilde
    python3 build.py

| Fil | Innhold |
|---|---|
| `tpl.html` | Design, meny, fargevelger og tegninger |
| `d.json` | Tekst på sidene |
| `guides.py` | Guidene etter idrett |
