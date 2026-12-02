### 16856 Serverteknologi – Databaseserver (programmering) {#h2-16856-serverteknologi-databaseserver}

| Felt | Oplysning |
|---|---|
| Fagnummer | 16856 |
| Hovedforløb | H2 |
| Varighed på H2 | 1 uge |
| Specialeretninger | DTP |
| Uddannelsesordning | Version 10 (1. august 2026) |
| Afsluttende bedømmelse | Standpunktskarakter |

#### Konkretisering af formål og indhold i undervisningen

I mindre grupper planlægger, installerer og administrerer lærlingene en databaseserver til gruppens fælles database. Hver lærling forbinder sin egen backend til databaseserveren. Lærlingene afprøver og dokumenterer serverens drift.

#### Læringsmål og didaktisk opbygning

<!-- KILDE: Uddannelsesordning 1205 Data v10, gældende fra 01-08-2026, datatekniker med speciale i programmering, fag 16856 niveau 2, målpindsnumre 12–22 i STIL-udtrækket. Lokal fagfordeling 2026, fanen Fagfordeling, AO13 = R. -->

Lærlingene arbejder først med installation, lagring og sikker adgang til databasen. Derefter afprøver de, hvordan serveren fungerer i drift, og hvordan gruppens database kan gendannes.

Efter undervisningen forventes det, at lærlingen har nået følgende mål.

**Installation og adgang**

- Lærlingen kan planlægge og gennemføre installationen af et relationsdatabasesystem, grundkonfigurere det og afsætte lagerplads til databasefilerne.
- Lærlingen kan forklare databasesystemets arkitektur, herunder systemtabeller, metadata og sammenhængen mellem logiske lagringsområder og fysiske databasefiler.
- Lærlingen kan oprette en database, administrere dens tabeller, indeks, views og constraints og konfigurere forbindelsen mellem klient og databaseserver.
- Lærlingen kan oprette og administrere brugerkonti og deres ressourcer, konfigurere autentificering og tildele rettigheder til kommandoer, views, stored procedures og funktioner.

**Drift og gendannelse**

- Lærlingen kan konfigurere og bruge grafiske administrationsværktøjer og administrere serveren med SQL.
- Lærlingen kan automatisere driftsopgaver og flytte data til og fra serveren.
- Lærlingen kan planlægge og afprøve en backupstrategi ved at tage backup, gennemføre restore og recovery og kontrollere de gendannede data.
- Lærlingen kan bruge databasestatistik og overvågning til at vælge og afprøve en optimering, fx en anden type indeks eller en ændring i en stored procedure.
- Lærlingen kan fejlfinde med databasesystemets indbyggede værktøjer og forklare, hvordan en beskadiget database kan genetableres.

#### Løbende evaluering og feedback i undervisningen

{{< var feedback-standard >}}

I den løbende dialog med den enkelte lærling giver underviseren feedback på

- opsætning af databaseserveren og applikationens adgang til data
- administration af brugere og rettigheder samt afprøvning af backup og gendannelse
- hvordan lærlingen undersøger driftsproblemer og begrunder sine valg.

#### Afsluttende bedømmelse (standpunktskarakter)

##### Bedømmelsesgrundlag

Gruppen afleverer én fælles databaseserverløsning. Hver lærling får en individuel standpunktskarakter ud fra sit aktuelle niveau i forhold til fagets mål.

| Element | Vægt |
|---|---:|
| Den enkelte lærlings praktiske arbejde, vurderet gennem observationer og løbende faglige samtaler | 40 % |
| Gruppens fælles databaseserverløsning med kort teknisk dokumentation | 30 % |
| Individuel fremlæggelse med demonstration af gruppens løsning og faglig samtale | 30 % |

##### Bedømmelseskriterier

Der lægges vægt på, at lærlingen

- sætter serveren op, så applikationen kan bruge databasen, og forklarer sammenhængen mellem databaseobjekter, metadata og fysisk lagring
- konfigurerer og kontrollerer, hvilke data og funktioner brugere og applikationer har adgang til
- administrerer serveren med grafiske værktøjer og SQL, automatiserer driftsopgaver og flytter data til og fra serveren
- begrunder backupstrategien og viser, at databasen kan bruges igen efter restore og recovery
- undersøger driftsfejl med indbyggede værktøjer og bruger databasestatistik og overvågning til at vurdere effekten af en optimering.

##### Væsentlige og uvæsentlige mangler

{{< var karakter-12-standard >}}

- Lærlingen kan selvstændigt administrere databasen, begrunde sine valg og efterprøve serverens drift og gendannelse.
- En mindre upræcis fagbetegnelse kan være uvæsentlig, når løsningen fungerer og forklaringen er dækkende.

{{< var karakter-02-standard >}}

- Lærlingen kan sætte en fungerende databaseserver op, administrere enkle rettigheder og gennemføre en gendannelse.
- Der kan være væsentlige mangler i fejlsøgningen og i forklaringen af databasens ydelse.
