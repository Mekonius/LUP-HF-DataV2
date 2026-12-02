### 17681 Objektorienteret programmering (del 2 af 2) {#h2-17681-objektorienteret-programmering-2-af-2}

| Felt | Oplysning |
|---|---|
| Fagnummer | 17681 |
| Hovedforløb | H2 |
| Varighed på H2 | 3 uger |
| Specialeretninger | DTP |
| Afsluttende bedømmelse | Standpunktskarakter |

#### Konkretisering af formål og indhold i undervisningen

Formålet med undervisningen er, at lærlingen kan udvikle en objektorienteret løsning med en tydelig ansvarsfordeling mellem klasserne. Lærlingen skal kunne begrunde og dokumentere sine designvalg. Undervisningen veksler mellem faglige oplæg, fælles gennemgang af kodeeksempler og individuelle kodeøvelser. I projektet udvikler lærlingen sin egen backend med et REST-API til frontenden. Al kode versionsstyres i Git.

#### Læringsmål og didaktisk opbygning

<!-- Kilde: Uddannelsesordning 1205 Data v10 2026, Datatekniker med speciale i pro, C155–C156, fag 17681, rutineret niveau. Lokal fordeling: del 1 omfatter mål 1–12, del 2 omfatter mål 13–28. Mål 14 omtaler funktion pointer/callback. Den lokale formulering beskriver callbackens funktion. Mål 28 handler om at forklare brugen af anonyme metoder og lambdaudtryk. -->

I del 2 bygger lærlingen videre på arbejdet med klasser, indkapsling, nedarvning og polymorfi fra del 1.

Efter undervisningen forventes det, at lærlingen har nået følgende mål.

**Objektorienteret design**

- Lærlingen kan definere et interface og implementere det i en klasse.
- Lærlingen kan give en funktion eller metode videre som callback, så en anden del af programmet kan kalde den.
- Lærlingen kan forklare, hvornår det er hensigtsmæssigt at bruge en anonym funktion, fx et lambdaudtryk.
- Lærlingen kan oprette og bruge en generisk klasse og en generisk metode eller funktion.
- Lærlingen kan udarbejde et UML-klassediagram og designe en enkel domænemodel med en klar ansvarsfordeling mellem klasserne.
- Lærlingen kan forklare betydningen af løs kobling og afhængigheder mellem moduler.

**Versionsstyring og dokumentation**

- Lærlingen kan anvende versionsstyring og dokumentere programmet under udviklingen samt begrunde formålet med begge dele.

**Tråde og synkronisering**

- Lærlingen kan udvikle en applikation med flere tråde og bruge frameworkets klasser til at udføre opgaver asynkront.
- Lærlingen kan anvende frameworkets klasser til synkronisering og forklare, hvordan flere tråde kan bruge fælles data sikkert (Thread Safety).
- Lærlingen kan forklare, hvad det betyder, at en ændring af fælles data sker som én udelelig operation (Atomic State), og redegøre for risikoen for deadlock, livelock og data race.

Forløbet går fra modellering af klasser og deres ansvar til arbejdet med interfaces, afhængigheder mellem moduler og sikker adgang til fælles data i en multitrådet applikation.

#### Løbende evaluering og feedback i undervisningen

{{< var feedback-standard >}}

I den løbende dialog med den enkelte lærling giver underviseren feedback på

- arbejdet med klasser og interfaces i kodeøvelserne og projektet
- sammenhængen mellem lærlingens designvalg, klassediagram og kode
- hvordan lærlingen håndterer fælles data i en multitrådet applikation.

#### Afsluttende bedømmelse (standpunktskarakter)

##### Bedømmelsesgrundlag

Ved afslutningen af del 2 gives én standpunktskarakter ud fra lærlingens aktuelle standpunkt i hele faget. Også ved den afsluttende fremlæggelse kan lærlingen vise, hvilke mål der nu er nået.

| Element | Vægt |
|---|---:|
| Individuelle kodeøvelser og projektarbejde, vurderet gennem observationer og løbende faglige samtaler | 50 % |
| Individuel aflevering af egen backend med REST-API og kort teknisk dokumentation | 20 % |
| Individuel fremlæggelse med demonstration af egen løsning og faglig samtale | 30 % |

##### Bedømmelseskriterier

Der lægges vægt på, at lærlingen

- anvender objektorienterede principper som indkapsling og polymorfi og viser, hvordan klassernes ansvar kommer til udtryk i domænemodel, UML-klassediagram og kode
- bruger selvudviklede interfaces til at begrænse afhængigheder mellem moduler og begrunder sine valg
- skriver kode, der kan bruges med forskellige typer, ved hjælp af generiske klasser og metoder eller funktioner
- bruger callbacks og kan forklare, hvornår et lambdaudtryk er hensigtsmæssigt
- udfører opgaver asynkront, beskytter data, som flere tråde deler, og forklarer sit valg af synkronisering
- bruger Git og dokumentation, så en anden udvikler kan forstå løsningen og følge ændringerne.

##### Væsentlige og uvæsentlige mangler

{{< var karakter-12-standard >}}

- Lærlingen forklarer sammenhængen mellem model, kode og modulernes ansvar, begrunder selvstændigt sine designvalg og viser, hvordan fælles data beskyttes.
- Mindre upræcise betegnelser i dokumentationen kan være uvæsentlige, når den faglige forklaring er korrekt.

{{< var karakter-02-standard >}}

- Lærlingen kan forklare de centrale klassers ansvar i en fungerende løsning og i hovedtræk beskrive, hvordan fælles data beskyttes.
- Der kan være væsentlige mangler i begrundelsen for afhængigheder mellem moduler eller valg af synkronisering.
