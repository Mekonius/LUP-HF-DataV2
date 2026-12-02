### 20556 Big Data modeller og datamodellering {#h4-20556-big-data-modeller-og-datamodellering}

| Felt | Oplysning |
|---|---|
| Fagnummer | 20556 |
| Hovedforløb | H4 |
| Varighed på H4 | 1 uge |
| Specialeretninger | DTP |
| Afsluttende bedømmelse | Standpunktskarakter |

#### Konkretisering af formål og indhold i undervisningen

I fagets projekt udformer og afprøver lærlingen en analytisk datamodel for at besvare et konkret spørgsmål. Lærlingen indsamler, lagrer og behandler data fra flere kilder og præsenterer resultatet, så andre kan efterprøve det.

#### Læringsmål og didaktisk opbygning

<!-- Kilde: Uddannelsesordning 1205 Data v10 2026, programmeringsarket C128, rutineret niveau, mål 1–13. Lokal fagfordeling, række 33. Lokalt faggrundlag: 20556_LUP_udkast_rutineret_v0.4.md og 20556_Underviser_Bedoemmelsesdesign.md. -->

Efter undervisningen forventes det, at lærlingen kan

- formulere et analysespørgsmål, kontrollere data fra flere kilder og beskrive deres vej fra kilde til resultat
- udforme og anvende en analytisk datamodel, forklare, hvad én række i en faktatabel repræsenterer (grain), og begrunde valget af dimensioner og de værdier, der måles eller beregnes (measures)
- sammenligne måder at organisere data i et SQL-baseret data warehouse på og forklare, hvad valget betyder for analysen
- begrunde valg af lagring og organisering, sammenligne relevante SQL- og NoSQL-lagre og beskrive mulighederne ved centrale og decentrale dataplatforme
- forklare, hvornår rå eller aggregerede data er nyttige, og hvordan versionering, bevaring og backup understøtter senere analyse og gendannelse
- opbygge og afprøve en pipeline, der kan køres igen, forklare forskellen på batch og streaming samt beskrive, hvor transformationen sker i ETL og ELT
- forklare, hvordan køer, afhængigheder og orkestrering indgår i et dataflow, og skitsere et enkelt design for en opgave, hvor parallel behandling er relevant
- hente og præsentere et analyseresultat, forklare dets begrænsninger og beskrive forskelle og sammenhænge mellem rapportering, dashboards og data mining.

Fælles eksempler og praktiske øvelser forbereder lærlingen på fagets projekt. Her arbejder lærlingen med autentiske datasæt og undersøger, hvordan valg af datamodel påvirker svaret på analysespørgsmålet.

#### Løbende evaluering og feedback i undervisningen

{{< var feedback-standard >}}

Underviseren giver feedback på

- sammenhængen mellem analysespørgsmålet, kilderne og datamodellen
- hvordan lærlingen kontrollerer beregninger og undersøger fejl i dataflowet
- om præsentationen besvarer spørgsmålet, og hvordan andre kan efterprøve resultatet.

Lærlingen bruger feedbacken til at justere sin model, pipeline eller forklaring.

#### Afsluttende bedømmelse (standpunktskarakter)

##### Bedømmelsesgrundlag

Standpunktskarakteren bygger på en individuel helhedsvurdering.

| Element | Vægt |
|---|---:|
| Løbende observationer og faglige samtaler om lærlingens arbejde med datamodellen og kontrol af resultatet | 30 % |
| Individuel aflevering af egen dataløsning med datamodel, dataflow, resultat og dokumentation | 35 % |
| Individuel demonstration af projektet og faglig samtale om modelvalg og analyseresultat | 35 % |

##### Bedømmelseskriterier

Der lægges vægt på, at lærlingen

- vælger, kontrollerer og lagrer relevante data fra flere kilder og viser, hvordan resultatet kan føres tilbage til kilderne
- sammenligner forskellige måder at organisere data i et data warehouse på og begrunder valget af datamodel ud fra analysespørgsmålet
- forklarer, hvad en række i faktatabellen repræsenterer, og hvorfor de valgte dimensioner og de målte eller beregnede værdier er relevante for analysen
- begrunder lagringsvalget og forklarer, hvad det betyder for ansvar, bevaring, gendannelse og brug af rå og aggregerede data
- afprøver et sammenhængende dataflow, forklarer valget mellem batch og streaming og beskriver, hvordan køer og orkestrering kan indgå
- skitserer, hvordan en egnet opgave kan udføres parallelt, og forklarer, hvornår det er relevant
- præsenterer et efterprøvbart resultat og forklarer dets begrænsninger
- forklarer forskelle og sammenhænge mellem rapportering, dashboards og data mining.

##### Væsentlige og uvæsentlige mangler

{{< var karakter-12-standard >}}

- Lærlingen viser en sammenhængende, afprøvet løsning og kan selvstændigt forklare, hvordan model og behandling påvirker resultatet. Centrale valg og relevante alternativer begrundes ud fra analysespørgsmålet.
- En mindre upræcis betegnelse i dokumentationen kan være uvæsentlig, når model, resultat og forklaring er fagligt korrekte.

{{< var karakter-02-standard >}}

- Lærlingen viser en brugbar datamodel og forklarer i hovedtræk, hvordan den samler data fra flere kilder. Lærlingen kan forklare, hvad resultatet viser, og pege på en begrænsning ved modellen.
- Der kan være væsentlige mangler i sammenligningen af dataplatforme eller i detaljerne i skitsen til parallel behandling.
