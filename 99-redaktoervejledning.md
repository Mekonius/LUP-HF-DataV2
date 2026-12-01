# Redaktørvejledning

## Redigér et eksisterende fag

1. Åbn fagets `.md`-fil i Quarto eller VS Code.
2. Vælg den visuelle editor, hvis du foretrækker en Word-lignende redigering.
3. Redigér almindelig tekst, punktopstillinger og tabeller.
4. Bevar Quarto-variablerne som `{{< var feedback-standard >}}`; de indsætter de fælles formuleringer automatisk.
5. Byg og kontrollér HTML-, PDF- og DOCX-udgaven før publicering.

## Opret et nyt fag

Kopiér filen `redaktion/SKABELON-fag.md` til den relevante hovedforløbsmappe. Omdøb filen efter mønstret `fagnummer-kort-fagnavn.md`, udfyld fagtabellen og erstat instruktionsteksten.

Indsæt derefter filen med en `include` under den relevante faggruppe i `05-laeringsmaal-og-bedoemmelse.md`, så den kommer med i de samlede dokumenter.

## AI-indhold og godkendelse

Følg [arbejdsgangen for AI-indhold](redaktion/AI-arbejdsgang.md). Bevar de synlige `AI INDHOLD`- og slutmarkeringer for nye forslag, der stadig afventer gennemgang. H3 og H5 er gennemgået af brugeren, og deres tidligere markeringer findes i Git-historikken. Forslag til vægte og bedømmelse må først anvendes, når de er fagligt godkendt. Menneskelig godkendelse og tekstens AI-oprindelse registreres hver for sig.

Forslag til ændret fagopdeling findes separat i [FORSLAG-fagopdeling.md](redaktion/FORSLAG-fagopdeling.md); de flytter ikke fag i den gældende arbejdsudgave.

## Fælles formuleringer

Fællesteksterne vedligeholdes centralt i `_variables.yml`. En ændring i en variabel slår igennem i alle fag, der bruger den. Fællestekster bør derfor kun ændres efter en redaktionel beslutning.

## Byg alle formater

Kør `scripts/build.sh` fra projektmappen. De færdige filer placeres i `_site`. Se `README.md` for installation og fejlfinding.
