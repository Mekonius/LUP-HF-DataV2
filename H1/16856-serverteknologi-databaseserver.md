### 16856 Serverteknologi - Databaseserver {#h1-16856-serverteknologi-databaseserver}

| Felt | Oplysning |
|---|---|
| Fagnummer | 16856 |
| Hovedforløb | H1 |
| Specialeretninger | ITS og DTI |
| Niveau | Rutineret |
| Varighed | 1 uge |
| Fagtype | Uddannelsesspecifikt fag, bundet med valgfrit niveau |
| Faggrundlag | Fagtabel gældende fra 1. august 2026, Datatekniker med speciale i inf, række 139 |
| Afsluttende bedømmelse | Standpunktskarakter |

#### Konkretisering af formål og indhold i undervisningen

Faget udvikler lærlingens kompetence til at installere, administrere, sikre, overvåge og genetablere en databaseserver baseret på et relationsdatabasesystem. Undervisningens lokale cases og værktøjer vælges så leverandøruafhængigt som de officielle mål tillader.

Undervisningen tager udgangspunkt i en organisation, der skal sætte en database fra det foregående fag i stabil drift. Lærlingen planlægger server, lagring, tjenester, adgang, jobs, backup, overvågning og klientforbindelser.

Lærlingen installerer et RDBMS, opretter databaseobjekter og brugere, konfigurerer rettigheder og automatiserede jobs og arbejder med backup, restore, import, eksport, performance og fejlfinding. Konkrete produkter kan variere, når de officielle mål tillader det.

Faget anvender datamodeller og SQL fra Grundlæggende databaseprogrammering og kombinerer dem med serverdrift, sikkerhed, backup og netværksforbindelser.

Undervisningen differentieres gennem stilladsering, valgfri kompleksitet og forskellige former for faglig støtte. Alle lærlinge arbejder med de samme officielle mål, mens opgavens omfang, graden af selvstændighed og kravene til analyse kan tilpasses lærlingens forudsætninger.

Digitale og AI-baserede hjælpemidler kan anvendes, når brugen er synlig og fagligt begrundet. Lærlingen skal kontrollere forslag, dokumentere væsentlige valg og selv kunne demonstrere, forklare og fejlrette det arbejde, der afleveres.

#### Læringsmål og didaktisk opbygning

**Officielle læringsmål på rutineret niveau**

12. Lærlingen kan, redegøre for arkitekturen for et relationsdatabasesystem RDBMS og herunder databasesystemets interne systemtabeller og metadata.
13. Lærlingen kan planlægge installationen af et RDBMS, samt foretage installationen og grundkonfiguration. Herunder lagringsallokering, logiske lagringsområder og tilhørende fysiske databasefiler.
14. Lærlingen kan oprette en database samt administrere centrale databaseobjekter (fx tabeller, indeks, views, constraints og brugere/rettigheder)
15. Lærlingen kan, som led i databasesikkerhed, oprette brugere, administrere brugerkonti, -rettigheder og -ressourcer samt anvende databasesystemets Authentication Modes.
16. Lærlingen kan, som led i databasesikkerhed, administrere tilladelser på kommandoer, Views, Stored Procedure og Funktioner på databasen.
17. Lærlingen kan konfigurere og benytte administrations-værktøjer til database-serveren, herunder automatisere administrative jobs og administrere database-serveren både med de grafiske administrationsværktøjer og med SQL-kommandoer.
18. Lærlingen kan, som led i datasikkerhed, udføre database backup, samt implementere en backup strategi, herunder udføre databaserestore og -recovery.
19. Lærlingen kan foretage optimering af performance på databasen-serveren bl.a. ved brug af forskellige former for indeksering, Stored Procedure og Statistics, samt brug af monitoreringsværktøj.
20. Lærlingen kan konfigurere en forbindelse mellem en client og en databaseserver.
21. Lærlingen kan flytte data til og fra database-serveren.
22. Lærlingen kan redegøre for metoder til at genetablere ødelagte databaser, og kan foretage fejlsøgning på problemer i database systemet, herunder fejlsøgning i database serveren ved hjælp af indbygget værktøjer (fx. Stored Procedures).

**Didaktisk progression**

- **Arkitektur og plan**
  - Lærlingen analyserer RDBMS, ressourcer, lagring og driftskrav.
- **Installation og struktur**
  - Lærlingen installerer systemet og etablerer database og centrale objekter.
- **Adgang og administration**
  - Lærlingen opretter brugere, rettigheder, værktøjer og automatiserede jobs.
- **Drift og beskyttelse**
  - Lærlingen arbejder med backup, restore, performance, monitorering og dataflytning.
- **Fejlfinding og recovery**
  - Lærlingen diagnosticerer fejl og demonstrerer kontrolleret genetablering.

**Sammenhæng mellem mål, aktiviteter og dokumentation**

| Officielt læringsmål | Praksisnære aktiviteter | Dokumentation og tegn på målopfyldelse |
|---|---|---|
| 12. Lærlingen kan, redegøre for arkitekturen for et relationsdatabasesystem RDBMS og herunder databasesystemets interne systemtabeller og metadata. | Undersøge RDBMS-arkitektur, systemtabeller og metadata i et installeret system. | Arkitekturdiagram og dokumenterede forespørgsler eller værktøjsvisninger af metadata. |
| 13. Lærlingen kan planlægge installationen af et RDBMS, samt foretage installationen og grundkonfiguration. Herunder lagringsallokering, logiske lagringsområder og tilhørende fysiske databasefiler. | Planlægge og udføre installation og grundkonfiguration med bevidste valg af logisk og fysisk lagring. | Installationsplan, konfigurationslog og demonstration af fungerende tjenester og databasefiler. |
| 14. Lærlingen kan oprette en database samt administrere centrale databaseobjekter (fx tabeller, indeks, views, constraints og brugere/rettigheder) | Oprette database og administrere tabeller, indeks, views, constraints og øvrige centrale objekter. | Administrationsscript, objektoversigt og test, som viser objekternes funktion. |
| 15. Lærlingen kan, som led i databasesikkerhed, oprette brugere, administrere brugerkonti, -rettigheder og -ressourcer samt anvende databasesystemets Authentication Modes. | Etablere brugere, konti, ressourcer og authentication modes efter et adgangsdesign. | Konto- og rolleoversigt samt login- og adgangstest for repræsentative brugere. |
| 16. Lærlingen kan, som led i databasesikkerhed, administrere tilladelser på kommandoer, Views, Stored Procedure og Funktioner på databasen. | Tildele og afprøve rettigheder til kommandoer, views, stored procedures og funktioner. | Rettighedsmatrix og dokumenterede positive og negative adgangstest. |
| 17. Lærlingen kan konfigurere og benytte administrations-værktøjer til database-serveren, herunder automatisere administrative jobs og administrere database-serveren både med de grafiske administrationsværktøjer og med SQL-kommandoer. | Administrere serveren med grafiske værktøjer og SQL og automatisere et relevant administrativt job. | Jobdefinition, udførelseslog og individuel demonstration af begge administrationsformer. |
| 18. Lærlingen kan, som led i datasikkerhed, udføre database backup, samt implementere en backup strategi, herunder udføre databaserestore og -recovery. | Udforme backupstrategi og gennemføre backup, restore og recovery i et kontrolleret scenarie. | Strategi, backup- og restorelog samt validering af databasens konsistens efter recovery. |
| 19. Lærlingen kan foretage optimering af performance på databasen-serveren bl.a. ved brug af forskellige former for indeksering, Stored Procedure og Statistics, samt brug af monitoreringsværktøj. | Måle performance og undersøge virkning af indeks, stored procedures, statistics og monitorering. | Før- og eftermålinger og faglig forklaring af en relevant optimering og dens begrænsninger. |
| 20. Lærlingen kan konfigurere en forbindelse mellem en client og en databaseserver. | Konfigurere og sikre forbindelse mellem klient og databaseserver. | Forbindelsesopsætning, netværks- og login-test samt dokumentation af nødvendige parametre. |
| 21. Lærlingen kan flytte data til og fra database-serveren. | Flytte data ind og ud af databaseserveren med kontrol af struktur og datakvalitet. | Import- og eksportlog, kontroltal og dokumenterede fejl eller transformationer. |
| 22. Lærlingen kan redegøre for metoder til at genetablere ødelagte databaser, og kan foretage fejlsøgning på problemer i database systemet, herunder fejlsøgning i database serveren ved hjælp af indbygget værktøjer (fx. Stored Procedures). | Analysere fejl og anvende indbyggede værktøjer til fejlsøgning og genetablering af en beskadiget database. | Fejlfindings- og recoverylog med symptom, årsag, handling, kontrol og læring. |

Detailplanen, konkrete teknologivalg, materialer og afleveringsfrister fremgår af skolens LMS.

#### Løbende evaluering og feedback i undervisningen

Evalueringen foregår løbende og bruges til at justere lærlingens arbejdsproces, faglige valg og forståelse. Feedback gives tæt på den aktivitet, som den vedrører, og knyttes til de officielle mål.

- Korte faglige samtaler ved planlægning, milepæle og afslutning af delopgaver.
- Direkte observation af fagligt arbejde, test, fejlfinding og dokumentation.
- Feedback på opgaveaflevering, faglige valg, resultater og næste læringsskridt.
- Fagfællefeedback på løsninger og overlevering efterfulgt af individuel refleksion.
- Individuel demonstration eller mundtlig kontrol, når afleveret materiale er udarbejdet med digitale eller AI-baserede hjælpemidler.

#### Afsluttende bedømmelse (standpunktskarakter)

Der gives en afsluttende standpunktskarakter efter 7-trinsskalaen. Karakteren udtrykker den samlede grad af målopfyldelse ved fagets afslutning. Bedømmelsen er individuel, også når dele af arbejdet er gennemført i en gruppe.

##### Bedømmelsesgrundlag

Bedømmelsen bygger på fire ligeværdige evidenskilder. Vægtningen skaber gennemsigtighed, men karakteren fastsættes som en faglig helhedsvurdering. Manglende demonstration af en central kompetence kan ikke opvejes alene af stærk dokumentation eller samarbejde.

| Bedømmelseselement | Vægtning | Det, der indgår i bedømmelsen |
|---|---:|---|
| Opgaveaflevering og dokumentation | 25 % | Installations- og konfigurationslog, objekt- og rettighedsoversigt, job, backupstrategi, restoretest, performancemålinger, dataflytning og recoveryrapport. |
| Løbende observation | 25 % | Installation, administration, sikkerhed, jobs, monitorering, backup, restore, performanceanalyse, fejlfinding og anvendelse af feedback. |
| Praktisk arbejde og individuel demonstration | 25 % | Fungerende databaseserver med relevante objekter, brugere og rettigheder samt demonstration af administration, dataflytning, backup, restore og fejlfinding. |
| Samarbejde og faglig kommunikation | 25 % | Planlægning, koordinering, videndeling, faglig overlevering og feedback. Kun lærlingens identificerbare, individuelle faglige bidrag indgår. |

AI-genereret tekst, kode eller konfiguration udgør ikke i sig selv dokumentation for kompetence. Materialet kan indgå, når lærlingen har valideret det og kan forklare, tilpasse, demonstrere og fejlrette resultatet.

##### Bedømmelseskriterier

Der lægges vægt på følgende tegn på, at lærlingen opfylder fagets mål:

| Bedømmelseskriterium | Tegn på faglig målopfyldelse |
|---|---|
| Arkitektur og installation | Lærlingen forklarer RDBMS-arkitekturen og etablerer en fungerende og dokumenteret installation. |
| Databaseobjekter | Database, tabeller, indeks, views og constraints administreres korrekt og reproducerbart. |
| Identitet og rettigheder | Brugere, authentication modes og tilladelser følger casens adgangskrav og er testet. |
| Administration og automatisering | Værktøjer, SQL-kommandoer og jobs anvendes kontrolleret og med forståelse for virkning. |
| Backup og recovery | Strategien passer til casen, og lærlingen kan validere backup, restore og genetablering. |
| Performance og fejlfinding | Målinger og systemdata bruges til at finde årsager og vurdere relevante forbedringer. |
| Forbindelse og dataflytning | Klientforbindelser og import eller eksport fungerer og kontrolleres for fejl og datakvalitet. |
| Dokumentation og ansvar | Driftsdokumentationen kan overleveres, og lærlingen forklarer eget arbejde og egne valg. |

##### Væsentlige og uvæsentlige mangler

Der skelnes mellem fejl, som rammer en central faglig kompetence, og fejl, som ikke ændrer den samlede dokumentation for målopfyldelse. Flere uvæsentlige mangler kan samlet blive væsentlige.

{{< var karakter-12-standard >}}

- Databaseserveren er stabilt installeret og dokumenteret med en klar sammenhæng mellem arkitektur, lagring og driftskrav.
- Objekter, brugere, authentication og rettigheder er konsekvent administreret og grundigt testet.
- Administrative jobs, klientforbindelser og dataflytning fungerer og kan forklares sikkert.
- Backup, restore og recovery er planlagt, afprøvet og valideret med relevante kontrolresultater.
- Lærlingen anvender målinger og systemdata selvstændigt til performancearbejde og fejlfinding.

{{< var karakter-02-standard >}}

- En grundlæggende fungerende databaseserver kan installeres og administreres med nogen støtte.
- Centrale databaseobjekter, brugere og rettigheder er oprettet og kan demonstreres.
- Et administrativt job, en klientforbindelse og en enkel dataflytning kan gennemføres.
- Backup og restore gennemføres på et minimalt acceptabelt niveau og kontrolleres overordnet.
- Lærlingen kan anvende grundlæggende værktøjer til monitorering og afgrænset fejlfinding.

**Eksempler på væsentlige og uvæsentlige mangler**

**Væsentlige mangler:**

- Databaseserveren eller den centrale database kan ikke etableres eller anvendes.
- Rettigheder eller authentication giver væsentlig uautoriseret adgang eller forhindrer nødvendig drift.
- Backup kan ikke anvendes til restore, eller recovery gennemføres uden kontrol af databasens tilstand.
- Dataflytning eller optimering udføres uden kontrol og medfører væsentligt datatab eller fejlagtige resultater.
- Lærlingen kan ikke demonstrere eller forklare eget administrations- og fejlfindingsarbejde.

**Uvæsentlige mangler:**

- En mindre dokumentationsoplysning mangler, uden at resultatet bliver uforståeligt.
- Der forekommer enkelte upræcise fagudtryk, som lærlingen selv kan korrigere.
- En ikke-kritisk fejl opdages og rettes af lærlingen efter en afgrænset kontrol.
- Præsentationen eller arbejdsloggen har mindre strukturelle mangler.
- Efter et enkelt afgrænset hint gennemfører lærlingen den relevante handling selvstændigt.
