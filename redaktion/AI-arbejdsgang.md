# AI-indhold og menneskelig redigering

## Besluttet arbejdsgang

AI må udarbejde forslag til manglende bedømmelsesgrundlag, kriterier, feedback, karakterkendetegn og procentfordeling. Det er en tilladelse til at skrive arbejdsudkast, ikke en faglig godkendelse af indholdet.

**Afgrænsning efter brugerens præcisering:** Markér kun de nye forslag, der udfylder konkrete mangler, samt nye erstatningsforslag til fejlbehæftet tekst. Eksisterende formålsbeskrivelser, didaktik og øvrig tekst skal ikke eftermarkeres generelt som AI-indhold. Afgræns blokken til selve tilføjelsen, så redaktøren let kan finde det, der skal arbejdes videre med.

AI må også skrive **inspiration til lokale læringsmål**. Disse forslag mærkes `AI INDHOLD – forslag til lokale læringsmål (inspiration)` og må ikke præsenteres som officielle uddannelsesmål eller få opdigtede målpindsnumre. Redaktøren skal efterfølgende sammenholde dem med den relevante uddannelsesordning, tilpasse dem og dokumentere måldækningen. En mangel på formelle mål er ikke løst alene ved at indsætte et AI-udkast.

1. AI skriver i en afgrænset blok med **AI INDHOLD** og **AI INDHOLD – SLUT**.
2. En fagansvarlig kontrollerer sammenhæng med fagets mål, den relevante ordning, de faktiske opgaver og den lokale praksis.
3. Fagansvarlig retter, godkender eller afviser forslaget og angiver navn/initialer og dato ved blokken.
4. Redaktion kontrollerer, at nye vægte er godkendt, summerer til 100 % og ikke ændrer officielle prøvebestemmelser.
5. Før offentliggørelse fastlægges en særskilt publiceringsversion. AI-markeringer fjernes ikke automatisk ved bygning eller ved en sproglig rettelse.

## Markering i fagfilerne

```markdown
::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

Forslaget står her. Nye procentvægte betegnes udtrykkeligt som foreslåede.

- Produkt eller aktivitet – 40 %
  - Konkret forklaring på, hvad lærlingen afleverer eller demonstrerer.

**AI INDHOLD – SLUT**
:::
```

Markeringerne er almindelig tekst og bevares derfor også uden HTML-farver i PDF og Word. AI-blokke må ikke indeholde afsnitsoverskrifter: afslut blokken før næste `####` eller `#####`.

## Oprindelse er ikke det samme som godkendelse

| Markering | Betydning |
|---|---|
| AI INDHOLD – forslag til faglig godkendelse | AI har skrevet forslaget; det er endnu ikke godkendt. |
| AI INDHOLD – forslag til lokale læringsmål (inspiration) | Lokale måludkast til redaktøren, ikke officielle målpinde. |
| KILDETEKST / TIDLIGERE BEARBEJDNING | Eksisterende materiale, hvis præcise forfatterskab ikke er dokumenteret på afsnitsniveau. Ikke en garanti for menneskelig oprindelse. |
| MENNESKESKREVET | Må kun bruges, når den navngivne redaktør bekræfter selv at have skrevet erstatningsteksten. |

En godkendelse kan registreres umiddelbart efter blokken som `Fagligt godkendt af: [navn], dato: [dato], omfang: [afsnit og vægte]`. Udfyld kun med en faktisk godkendelse. AI-oprindelsen bevares, også når teksten er godkendt eller efterfølgende bearbejdet af et menneske.

## Afgrænsning for denne udgave

- LUP'en er planlagt til 2026/27 og frem og omfatter også eksisterende hold. Henvisningen `10.41` er endnu ikke verificeret som officiel ordning/bekendtgørelse.
- De eksisterende 73 fagplaceringer og alle opdelte fag er bevaret.
- Forslag til opdeling ligger separat i `FORSLAG-fagopdeling.md` og er ikke implementeret i fagplanen.
- Nye vægte gælder kun det pågældende foreslåede bedømmelsesgrundlag. De må ikke læses som nye bestågrænser eller som en automatisk beregning af en officiel karakter.
- H6 har ikke et dokumenteret prøvegrundlag i projektet. AI-udkast dér beskriver mulige lokale projektaktiviteter, ikke officielle svendeprøvekrav.

## Gennemgang af H3 og H5 – 1. december 2026

Brugeren har oplyst at have gennemgået fagfilerne på H3 og H5 og bedt om, at de synlige AI-markeringer fjernes. Der er fjernet markeringer omkring 56 tekstblokke på H3 og 28 på H5; fagteksten er bevaret. De tidligere markeringer findes i Git-revision `937afed` og i ændringshistorikken. Fjernelsen ændrer ikke tekstens oprindelse og dokumenterer ikke i sig selv kontrol mod den relevante uddannelsesordning. Nye AI-forslag efter denne gennemgang skal fortsat markeres efter arbejdsgangen ovenfor.

Det særskilte H3-Scrum-udkast fra Git-revision `3a1ba3a` er efterfølgende samlet med denne gennemgåede version. Den fælles beskrivelse og henvisningerne i fem H3-fag er indsat uden tidligere AI-markeringer, så de ikke genindføres ved en senere sammenfletning.

H6-beskrivelserne for DTI og DTP er harmoniseret efter brugerens beslutning om samme generelle projektkrav med specialespecifikke eksempler. De officielle prøvebestemmelser er fortsat markeret til kildekontrol.

## Eksisterende tekst

Eksisterende formål, didaktik og bedømmelsestekst bevares uden brede, efterfølgende AI-markeringer. Det ændrer ikke teksten og er ikke en påstand om, at alle tidligere formuleringer er menneskeskrevne. Markeringerne bruges til at udpege de nye forslag til mangler, ikke til at klassificere hele LUP'ens historik.

Kildetekst med et konstateret emnemismatch må ikke forsvinde sporløst. Hvis den erstattes af et AI-forslag, bevares den i en redaktionel kildekommentar, så en fagansvarlig kan sammenligne og vælge.
