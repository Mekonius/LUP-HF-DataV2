### 17683 IoT og Embeddede Linux systemer {#h4-17683-iot-og-embedded-linux-systemer}

| Felt | Oplysning |
|---|---|
| Fagnummer | 17683 |
| Hovedforløb | H4 |
| Varighed på H4 | 1,2 uger |
| Specialeretninger | DTP |
| Afsluttende bedømmelse | Standpunktskarakter |

#### Konkretisering af formål og indhold i undervisningen

Lærlingen bygger videre på erfaringerne fra Linux-faget og arbejder individuelt med at sætte en embedded Linux-enhed op som gateway. Lærlingen udvikler en applikation, der behandler sensordata på enheden og sender dem videre til et centralt system eller en cloudtjeneste.

#### Læringsmål og didaktisk opbygning

<!-- Kilde: Uddannelsesordning 1205 Data v10 2026, programmeringsarket C81, avanceret niveau, mål 1–8. Lokal placering og varighed: Fagfordeling, række 31. Mål 3 nævner WinSCP og PuTTY som eksempler på eksterne klienter. -->

Efter undervisningen forventes det, at lærlingen kan

- installere og konfigurere Linux på en embedded enhed, forklare filsystemets opbygning og bruge almindelige shellkommandoer
- administrere enheden fra en anden computer med et klientprogram og installere, opgradere og afinstallere software fra en shell
- konfigurere brugerprofiler og rettigheder, så brugere og tjenester har den adgang, de har brug for
- udvikle og køre en applikation på enheden, som læser sensordata, behandler dem lokalt og sender resultatet til et centralt system eller en cloudtjeneste
- følge relevante sikkerhedsanvisninger for enheden, vurdere, hvilke opdateringer enheden har brug for, og begrunde valget af fremgangsmåde.

Undervisningen knytter arbejdet med installation og fjernadministration til udvikling og afprøvning af lærlingens egen applikation.

#### Løbende evaluering og feedback i undervisningen

{{< var feedback-standard >}}

Underviseren giver feedback på lærlingens opsætning af enheden, brug af shell og valg af rettigheder. Undervejs drøfter de, hvordan applikationen behandler og videresender sensordata.

#### Afsluttende bedømmelse (standpunktskarakter)

##### Bedømmelsesgrundlag

Standpunktskarakteren bygger på en individuel helhedsvurdering.

| Element | Vægt |
|---|---:|
| Løbende observationer og faglige samtaler om lærlingens arbejde med opsætning af Linux-enheden, programmering og afprøvning | 45 % |
| Individuel aflevering af kode og konfiguration til løsningen samt en kort driftsvejledning | 25 % |
| Individuel demonstration af gatewayen og faglig samtale om opsætning, kode og data fra sensoren | 30 % |

##### Bedømmelseskriterier

Der lægges vægt på, at lærlingen

- installerer et fungerende system og kan forklare, hvor applikationens filer og konfiguration findes
- bruger en ekstern klient og en shell til at administrere software, brugerprofiler og rettigheder
- viser, hvordan egen kode på enheden læser, behandler og videresender sensordata, og kontrollerer, at modtageren får de forventede data
- følger relevante sikkerhedsanvisninger og forklarer, hvilke opdateringer der er nødvendige for enheden og dens applikation.

##### Væsentlige og uvæsentlige mangler

{{< var karakter-12-standard >}}

- Lærlingen kan selvstændigt sætte enheden i drift, forklare, hvordan applikationen behandler og videresender sensordata, og begrunde valget af adgangsrettigheder og fremgangsmåde for opdatering.
- En mindre unøjagtighed i dokumentationen kan være uvæsentlig, når opsætningen og dataenes vej gennem systemet kan efterprøves.

{{< var karakter-02-standard >}}

- Lærlingen kan sætte Linux-enheden op, bruge en ekstern klient til grundlæggende administration og demonstrere en applikation, der læser, behandler og videresender sensordata.
- Der kan være væsentlige mangler i dokumentationen eller i forklaringen af rettigheder og løbende opdatering.
