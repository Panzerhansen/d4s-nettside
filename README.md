# D4S - test av ny nettside

Klikkbart designforslag for Design4Sport (d4s.no). Dette er ikke den offisielle nettsiden.

**Se siden:** https://panzerhansen.github.io/d4s-nettside/

- 54 sider, hver med egen adresse, tittel, beskrivelse og delingsbilde
- Rene HTML-filer uten rammeverk, med ett felles stilark og ett skript
- Strukturerte data: Organization, BreadcrumbList, FAQPage, Article og Service
- Skjemaet sender ingenting
- Alle sidene er merket `noindex`. Den må fjernes, og adressene i `BASE` byttes, når siden skal ut på d4s.no

## Endre innhold

Alt ligger i `kilde/`. Bygg på nytt slik (krever Python, Playwright og Chrome):

    cd kilde
    python3 build.py .. --og

| Fil | Innhold |
|---|---|
| `tpl.html` | Design, tegninger, meny og fargevelger |
| `d.json` | Grunntekst på sidene |
| `edit.py` | Justeringer av tekst, nye sider og beskrivelser |
| `guides.py` | Guidene etter idrett |

Skriftene Saira Condensed og Schibsted Grotesk er lisensiert under SIL Open Font License.
