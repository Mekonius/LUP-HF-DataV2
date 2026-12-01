# LUP HF Data prototype

Dette er en modulær Quarto-prototype for AARHUS TECHs lokale undervisningsplan for data- og kommunikationsuddannelsen. Projektet indeholder 73 fagplaceringer fra H1 til H6.

Arbejdsudgaven omfatter IT-supporter samt datatekniker med speciale i infrastruktur eller programmering. Cybersikkerhedsspecialet er udeladt, fordi undervisningen endnu ikke er gennemført lokalt. Fag 17509 Cybersecurity Operations bevares under infrastruktur og programmering.

## Indhold

- samme overordnede kapitelstruktur og overskriftshierarki som LUP-skabelonen for personvognsmekaniker
- én almindelig Markdown-fil (`.md`) pr. fag i mapperne `H1` til `H6`
- genbrugelige standardtekster i `_variables.yml`
- en kopiklar fagsskabelon i `redaktion`
- HTML med navigation og søgning
- PDF genereret med Quarto og den indbyggede Typst-motor
- DOCX genereret med Quarto og en fælles Word-referencefil

## Redigering

Arbejdsudgaven er planlagt til **2026/27 og frem**, også for eksisterende hold. H1–H6 og fagopdelingerne bevares. Den præcise ordning bag henvisningen `10.41` skal fortsat verificeres.

Nye forslag til bedømmelse og vægtning, som stadig afventer gennemgang, står i synlige `AI INDHOLD`-blokke. Tidligere markeringer i H3 og H5 er fjernet efter brugerens gennemgang og kan ses i Git-historikken. Se [AI-arbejdsgangen](redaktion/AI-arbejdsgang.md) og den separate fil med [forslag til fagopdeling](redaktion/FORSLAG-fagopdeling.md). Forslag er ikke det samme som godkendt undervisnings- eller prøvegrundlag.

Åbn projektmappen i VS Code med Quarto-udvidelsen installeret. Åbn en `.md`-fil, og vælg **Visual** for en redigering, der minder om en almindelig tekstbehandler.

Fælles tekst indsættes med Quarto-variabler som:

```text
{{< var feedback-standard >}}
```

Bevar disse linjer, medmindre den fælles tekst bevidst skal erstattes af en fagspecifik formulering. Selve fællesteksterne vedligeholdes ét sted i `_variables.yml`.

Fag, der er fordelt over flere hovedforløb, har én fil pr. del. Delnummer, hovedforløb, vejledende målpinde og tema står i fagets faktatabel. Den samlede opdeling kan ses under **Opdelte fag** i `02-opbygning-fagstruktur.md`.

## Bygning

Kontrollér indhold og AI-markeringer uden at ændre filer:

```bash
python3 scripts/audit_content.py
```

Quarto skal være installeret eller ligge lokalt i `.tools/quarto`. Kør derefter:

```bash
./scripts/build.sh
```

Resultaterne ligger i `_site`:

- `index.html` og de øvrige HTML-sider
- `lup-hf-data-prototype.pdf`
- `lup-hf-data-prototype.docx`

Start en lokal forhåndsvisning med:

```bash
./scripts/preview.sh
```

## Tilføj et fag

1. Kopiér `redaktion/SKABELON-fag.md` til den relevante hovedforløbsmappe.
2. Omdøb filen til `fagnummer-kort-fagnavn.md`.
3. Udfyld faginformationen og de faste afsnit.
4. Redigér teksten i Visual Editor.
5. Indsæt filen med en `include` under den relevante faggruppe i `05-laeringsmaal-og-bedoemmelse.md`.
6. Kør `./scripts/build.sh`, og kontrollér alle tre outputformater.

## Overskriftshierarki

Den officielle LUP bruger følgende struktur:

- `#` til hovedkapitler
- `##` til underafsnit og faggrupper
- `###` til det enkelte fag
- `####` til fagets faste beskrivelser
- `#####` til bedømmelsesgrundlag, bedømmelseskriterier samt væsentlige og uvæsentlige mangler

Under bedømmelsesgrundlaget står selve bedømmelseselementet som hovedpunkt, mens forklaringen indrykkes som underpunkt. Mangler hele grundlaget, vises overskriften `DER MANGLER BEDØMMELSESGRUNDLAG` tydeligt i dokumentet.

## Kildestatus

Prototypen er baseret på den 77-siders udskrift `lup-hf-data.pdf` fra 25. april 2025 og den ældre fagbeskrivelse for fag 16471. Indholdet er struktureret og sprogligt normaliseret med henblik på afprøvning. Det skal fagligt og redaktionelt godkendes, før materialet kan publiceres som officiel LUP.
