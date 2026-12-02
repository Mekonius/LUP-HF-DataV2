### 16474 Databaseprogrammering (del 2 af 3) {#h2-16474-databaseprogrammering-2-af-3}

| Felt | Oplysning |
|---|---|
| Fagnummer | 16474 |
| Hovedforløb | H2 |
| Varighed på H2 | 1 uge |
| Specialeretninger | DTP |
| Afsluttende bedømmelse | Delkarakter |

#### Konkretisering af formål og indhold i undervisningen

Lærlingene arbejder i mindre grupper om at designe, programmere og optimere en fælles relationel database. Hver lærling forbinder sin egen backend til databasen. Gruppen dokumenterer løsningen.

#### Læringsmål og didaktisk opbygning

<!-- KILDEGRUNDLAG: Uddannelsesordning 1205 Data v10 2026, arket for programmeringsspecialet, fag 16474, niveau 3, C52/C53. De lokale mål dækker målpind 10–17. Normalisering (17) bygger videre på del 1. Indeks og målinger (15–16) behandles samlet. Lokal fordeling jf. IU's undervisningsvejledning og skolens Fagfordeling, række 26, DTP. -->

I del 1 arbejdede lærlingene med at normalisere en mindre database. I del 2 normaliserer de projektets fælles database og undersøger, hvordan valget af indeks påvirker forespørgslernes ydeevne.

Efter undervisningen i del 2 forventes det, at lærlingen kan

- normalisere en relationel database og forklare, hvordan opdelingen i tabeller mindsker risikoen for dobbeltregistrering og fejl ved opdatering
- forklare, hvorfor databasen har brug for constraints, og hvordan fremmednøgler sikrer referenceintegritet mellem tabeller
- bruge parametre og kontrolstrukturer i SQL og oprette, ændre og slette stored procedures til administration og databehandling
- oprette og vedligeholde triggers, der håndhæver databasens regler, når data ændres
- styre adgangen til data med SQL-rettigheder og anvende en egnet metode til at forebygge SQL Injection
- oprette og justere indeks og dokumentere deres virkning ved at måle ydeevnen på en stor database.

#### Løbende evaluering og feedback i undervisningen

{{< var feedback-standard >}}

I den løbende dialog med den enkelte lærling giver underviseren feedback på

- hvordan databasens design og integritetsregler sikrer sammenhængen mellem data
- SQL-koden og de valg, lærlingen træffer om adgang og ydeevne.

#### Afsluttende bedømmelse (delkarakter)

##### Bedømmelsesgrundlag

Gruppen afleverer én fælles database. Hver lærling får en individuel delkarakter ud fra sit aktuelle niveau i forhold til målene for del 2. Også ved den afsluttende fremlæggelse kan lærlingen vise, hvilke mål der nu er nået.

| Element | Vægt |
|---|---:|
| Den enkelte lærlings praktiske arbejde, vurderet gennem observationer og løbende faglige samtaler | 40 % |
| Gruppens fælles databaseløsning med SQL-kode og kort teknisk dokumentation | 30 % |
| Individuel fremlæggelse med demonstration af gruppens løsning og faglig samtale | 30 % |

##### Bedømmelseskriterier

Der lægges vægt på, at lærlingen

- begrunder opdelingen i tabeller og forklarer, hvordan nøgler og constraints holder data konsistente
- bruger parametre og kontrolstrukturer i SQL og viser, hvordan stored procedures og triggers løser opgaver i databasen
- styrer brugernes adgang til data, beskytter løsningen mod SQL Injection og begrunder sit metodevalg
- bruger målinger til at vurdere, hvilken virkning et indeks har på forespørgslerne, og begrunder sit valg.

##### Væsentlige og uvæsentlige mangler

{{< var karakter-12-standard >}}

- Lærlingen kan begrunde databasens design, forklare samspillet mellem integritetsregler og SQL-kode og underbygge optimeringen med målinger.
- En mindre upræcis fagbetegnelse kan være uvæsentlig, når den faglige forklaring er korrekt.

{{< var karakter-02-standard >}}

- Lærlingen kan forklare centrale valg i en fungerende database, anvende grundlæggende integritetsregler og sikre adgangen til data.
- Der kan være væsentlige mangler i begrundelsen for normaliseringen eller i tolkningen af målingerne.
