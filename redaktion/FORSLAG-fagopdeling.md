# Forslag til indholdsopdeling af fag

## Ramme og status

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

Forslaget gælder arbejdet med LUP'en for **2026/27 og frem**, inklusive eksisterende hold. H1–H6, de 73 fagplaceringer og jeres opdeling i »1 af 2«, »1 af 3« osv. bevares. Der foreslås ingen ændring af vagtplaner, bemanding, antal skoledage eller specialeretninger.

Forslagene handler om, hvad de eksisterende dele hver især skal fokusere på, og hvad der gives videre til næste del. De er ikke implementeret som nye formelle målpindsfordelinger. Den præcise ordning bag henvisningen **10.41** skal verificeres, før måldækningen kan godkendes.

**AI INDHOLD – SLUT**
:::

## Forslag til de seks opdelte fag

### Objektorienteret programmering – H1 og H2

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Muligt materiale til næste del |
|---|---|---|
| H1 – 1 af 2 | Grundlæggende klasser, objekter, indkapsling og samarbejde mellem objekter. Brug små overskuelige programmer, før flere teknikker kombineres. | Et lille program, et klassediagram og noter om designvalg og kendte begrænsninger. |
| H2 – 2 af 2 | Interfaces, design patterns, løs kobling, callbacks og asynkronitet. Lad lærlingen forbedre eller udskifte en tidligere løsning og begrunde forskellen. | Dokumenteret kode med test af relevant delt tilstand og en forklaring af arkitekturen. |

- **Progression**
  - H2 kan starte med en kort diagnostisk opgave, så lærlinge fra forskellige hold får afklaret forudsætningerne uden at flytte undervisning mellem hovedforløb.
- **Måldækning til kontrol**
  - De lokale filer viser 2–10 og 11–19. Målpind 1 og 20–22 samt forskellen mellem lokalt fagnummer 17681 og vejledningens 16880-2 skal kontrolleres. Numrene ændres ikke med dette forslag.

**AI INDHOLD – SLUT**
:::

### Databaseprogrammering – H1, H2 og H3

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Mulig afsluttende aktivitet i delen |
|---|---|---|
| H1 – 1 af 3 | Grundlæggende SQL, tabeller og læsning og ændring af data. | En samling reproducerbare SQL-opgaver med forklaring af forventede resultater. |
| H2 – 2 af 3 | Databasedesign, relationer, nøgler, integritet og begrundelse af modellen. | Et ER-diagram og en database, hvor designet efterprøves med konkrete data. |
| H3 – 3 af 3 | ORM, forholdet mellem domænemodel og database og valg mellem databasetyper. | En applikation med ORM og en begrundet sammenligning med en dokumentdatabase. |

- **Progression**
  - Genbrug eventuelt samme case, men gør hver del gennemførlig med et udleveret startgrundlag, så manglende adgang til tidligere afleveringer ikke blokerer lærlingen.
- **Måldækning til kontrol**
  - De lokale filer viser 2–9, 10–17 og 18–22. Målpind 1 og 23–24 skal kortlægges ud fra deres verificerede ordlyd. Der reserveres ikke nye skoledage og opfindes ikke målindhold.

**AI INDHOLD – SLUT**
:::

### Clientsideprogrammering – H1 og H2

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Mulig afsluttende aktivitet i delen |
|---|---|---|
| H1 – 1 af 2 | Semantisk HTML, CSS, formularer, layout og responsivitet. | En webside, som kan forklares og afprøves ved flere skærmstørrelser. |
| H2 – 2 af 2 | JavaScript, DOM, hændelser og interaktivitet samt de biblioteker, som den relevante ordning kræver. | En interaktiv klient med validering og dokumenterede fejltilfælde. |

- **Sammenhæng mellem mål og bedømmelse**
  - H1's nuværende bedømmelsestekst omtaler også JavaScript og DOM. Fagansvarlig bør afgøre, hvad der er introduktion på H1, og hvad der først skal bedømmes på H2. Teksten er ikke automatisk flyttet eller slettet.
- **Måldækning til kontrol**
  - De lokale filer viser 2–9 og 10–19. Målpind 1 skal placeres efter kildekontrol. jQuery må ikke blot fjernes eller erstattes, før kravene i den relevante ordning er afklaret.

**AI INDHOLD – SLUT**
:::

### GUI-programmering – H2 og H3

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Mulig afsluttende aktivitet i delen |
|---|---|---|
| H2 – 1 af 2 | Desktopbrugerflade, controls, events, UI-pattern, livscyklus og responsiv afvikling. | En desktopapplikation med en enkel brugertest og en asynkron aktivitet. |
| H3 – 2 af 2 | SPA, komponenter, routing, services, asynkrone HTTP-kald og debugging. | En SPA-klient med tydeligt dataflow, fejltilstande og en forklaring af sikkerhedsgrænsen til serveren. |

- **Samspil med andre fag**
  - På H3 kan et udleveret API bruges, hvis lærlingens eget serversideprojekt endnu ikke er klar. GUI-bedømmelsen bør fokusere på klientens kompetencer, selv om projektet bruger en database.
- **Måldækning til kontrol**
  - De lokale filer viser 2–10 og 11–17; målpind 1 afventer placering. De nye GUI-bedømmelsesudkast er særskilt AI-markerede, fordi den tidligere tekst indeholdt elementer fra andre fag.

**AI INDHOLD – SLUT**
:::

### Serversideprogrammering – H3 og H5

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Mulig afsluttende aktivitet i delen |
|---|---|---|
| H3 – 1 af 2 | Webapplikation og API, routing, validering, dataadgang, test, exceptions og grundlæggende sikkerhed. | En afgrænset serverløsning med test og dokumenteret deployment. |
| H5 – 2 af 2 | Fordybelse i kryptering og sikkerhed og vurdering af tekniske valg i en samlet løsning. | Et sikkerhedsreview og en kontrolleret forbedring med dokumenteret før/efter-resultat. |

- **Progression**
  - Grundlæggende sikkerhed skal indgå fra H3; H5 er en uddybning og må ikke læses som tilladelse til usikre løsninger på H3.
- **Måldækning til kontrol**
  - Lokal opdeling er 2–13 på H3 og 14–15 på H5. Projektets registrering af IU-vejledningen viser et overlap på 14–15. Fagansvarlig bør afgøre, om overlappet skal beskrives som introduktion og fordybelse, og kontrollere målpind 1. Den eksisterende fordeling ændres ikke her.

**AI INDHOLD – SLUT**
:::

### IT Service Management II – H3 og H4

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

| Eksisterende del | Foreslået fokus og afgrænsning | Mulig afsluttende aktivitet i delen |
|---|---|---|
| H3 – 1 af 2 | Problem management, årsagsanalyse, workaround og genbrugelig viden. | En dokumenteret problemsag og en vidensartikel, som en kollega kan afprøve. |
| H4 – 2 af 2 | Ændringer, risici, test, release, deployment og tilbagerulning. | Et change-forløb, hvor en løsning fra en problemsag afprøves og sættes kontrolleret i drift i et testmiljø. |

- **Progression**
  - Brug gerne en sammenhængende case: H3 undersøger et tilbagevendende problem; H4 styrer den ændring, der kan løse det. Giv et komplet casegrundlag ved begyndelsen af hver del.
- **Måldækning til kontrol**
  - Fordelingen 1–4 og 5–8 er et lokalt forslag i de eksisterende filer, ikke en dokumenteret obligatorisk H3/H4-fordeling. Både fordelingen og del-/slutbedømmelsen kræver faglig godkendelse.

**AI INDHOLD – SLUT**
:::

## Fag med samme nummer er ikke altid dele af samme forløb

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

Cloudteknologi på H1 for ITS/DTI og H2 for DTP samt Cybersecurity Operations på H3 for DTI og H5 for DTP er forskellige specialeretningers placeringer. De bør ikke omdøbes til »1 af 2« og »2 af 2«, som om samme lærling nødvendigvis gennemfører begge.

Det samme princip gælder eksempelvis IT-kravspecifikation og Systemudvikling og projektstyring med separate DTI- og DTP-filer: genbrug fælles principper, men behold særskilte cases og relevant faglig bedømmelse.

Dette forslag opretter ikke en fagplan for specialet cybersikkerhed. Det kræver en særskilt beslutning om omfang og den tilhørende fag- og måloversigt.

**AI INDHOLD – SLUT**
:::

## Forslag til godkendelse uden ændring af skemaet

::: {.ai-indhold}
**AI INDHOLD – forslag til faglig godkendelse**

1. Knyt hvert hold til en verificeret uddannelsesordning og kontroller henvisningen 10.41.
2. Lav en måldækningsoversigt pr. opdelt fag: officiel målpind, introduktion, øvelse, dokumentation og afsluttende vurdering.
3. Kontrollér, at alle mål er dækket inden for de allerede planlagte skoleophold. Gentagelser skal have et tydeligt progressionsformål.
4. Lad fagansvarlige godkende delene samlet og kontrollere, at en delkarakter og den afsluttende karakter anvendes korrekt.
5. Ændr først fagbeskrivelsernes formelle fordeling efter godkendelse. Registrér navn, dato og beslutning i stedet for blot at fjerne AI-markeringerne.

**AI INDHOLD – SLUT**
:::

## Grundlag for forslaget

Den eksisterende placering og de registrerede målpindsintervaller kan ses i [fagoversigten](../02-opbygning-fagstruktur.md). Fagfilerne i H1–H6 er den lokale indholdskilde. [IU's undervisningsvejledning](https://iu.dk/media/cc1h4vhk/undervisningsvejledning-data-og-kommunikationsuddannelsen.pdf) og den relevante version i [STILs uddannelsesordninger](https://hentdata.stil.dk/uddannelser) er kontrolkilder, ikke dokumentation for, at dette AI-forslag allerede er godkendt.
