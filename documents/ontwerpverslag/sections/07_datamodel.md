# Datamodel en gegevensverwerking

Dit hoofdstuk beschrijft het voorgestelde domein model, de relationele structuur en de data regels voor de POC van de Sign-Up tool. Het vertaald de requirements uit de analyse, de workflows uit het functioneel design (hoofdstuk 5) in een model dat geimplementeerd kan worden met Django en PostgreSQL (hoofdstuk 6). Het model beschrijft de course-context, evenement planning, registraties, authorisatie informatie. Becijfering en resultaten vallen hier expliciet niet onder (NF-PS-03). 

Uit de requirement volgen de behoeften voor configureerbare tijdslots, pauzes, registraties, deelnemer overviews, privacy en simultaan gebruik (FN-ETM-03/04/06, FN-SR-01/05/09, FN-DRO-02/05, NF-PS-01/02/08 en NF-BDI-01). Meer gedetaileerde regels rond de lunch, pauze verdelingen, rest tijden, en herplannen van het schema zijn ontwerp beslissingen die gemaakt zijn tijdens het uitwerken van dit hoofdstuk. 

## Domeinmodel en scheiding van verantwoordelijkheden

Het domeinmodel heeft 4 gerelateerde gebieden:  
- 1. Indentiteit en course context van Brightspace  
- 2. Configuratie van evenementen en de gemaakte planning  
- 3. Registraties en capaciteit managment  
- 4. Auditeerbare administrative acties  

@fig:domain-overview laat de relaties zien op een conceptueel niveau, zonder kolomnamen. De drie kleinere relatie-diagramen geven meer detail. Voor de leesbaarheid worden herhaalde entiteiten, zoals `Event`, alleen met de relevante velden getoond. Samen representeren ze een model.

![Conceptueel overzicht van de Sign-Up Tool domein model](assets/generated/domeinoverzicht.png){#fig:domain-overview width=90%}

Een `Event` behoort tot een `Course` binnen de POC. Het heeft een of meer `EventDay`. Elke dag kan meerdere `AvailabilityPeriod` bevatten. De plannings service transformeert deze gegevens in `TimeSlot` en `NonRegistratieBlock`. `Registratie` refereert aan een tijdslot en niet aan aan pauze of een buffer. Dit scheidt de configuratie van een evenement, de planning en de registraties van de studenten. 

### Alternatieven

Als alternatief is overwogen om alle plannings items op te slaan als een generiek blok met een type-veld. Een generiek blok zou de chonologische weergave sterk versimpelen, maar mixt ook verschillende invarianten. Alleen registraties slots hebben een capaciteit en registraties, terwijl lunch, pauzes en buffer die niet hebben. In het gekozen ontwerp blijven `TimeSlot` en `NonRegistratieBlock` gescheiden entiteiten. De interface kan nog steeds een tijdlijn maken door het combineren van de velden. 

Op een zelfde manier zijn `EventDay` en `AvailabilityPeriod` niet samengevoegd. De eerste representeerd de kalenderdag met de lunch voorkeuren, terwijl de laatste de eigenlijke periodes van beschikbaarheid voorstelt, deze kunnen meerder blokken op dezelfde dag zijn. Hiermee blijft het mogelijk om meerdere blokken te kunnen gebruiken, bv 9:00-12:00 en 14:00-17:00 zonder het gat als een lunch of pauze weer te geven. 

## Brightspace context, identiteit en toegang

@fig:context-erd geeft de entiteiten die de Sign-Up Tool verbinden met de geauthentiseerde course context. Het ontwerp gebruikt `LtiDeployment`, `Course`, `UserAccount` en `CourseAccess` in plaats van het volledig dupliceren van Brightspace organisatie- of inschrijvingsmodel. In @tbl:identity staat een korte uitleg. 

![ERD voor LTI identiteit en course gebasseerde toegang](assets/generated/context_erd.png){#fig:context-erd width=90%}

De LTI 1.3 specificatie geeft de `deployment_id` als identifier van een specifieke platform-tool integratie. Het toevoegen in LTI berichten is verplicht; de database tabel `LtiDeployment` is niet verplicht door de standaard. Deze lokaal onderbrengen is een bewuste ontwerp keuze om tot een scheiding tussen integratie configuratie en van courses en evenementen. Voor de eenvoudig opzet van de POC zou een configuratie setting volstaan, maar een tabel maar de relatie expliciet en ondersteunt uitbreidinging in de toekomst. Elke course is geassocieerd met een `LtiDeployment` door foreign key. Daarnaast is de combinatie van `deployment_id` en `context_id` een unieke indentificatie voor een course binnen de applicatie. Dit in navolging van de LTI 1.3 specificatie, dat vereist dat context indentifiers uniek moeten zijn binnen een deployment, maar garandeert niet dat deze uniek zijn tussen deployments [@1edtechLtiImplementation; @d2lLtiAdvantage].

| Entiteit | Verantwoordelijkheid | Voorgestelde identificatie |
|---|---|---|
| `LtiDeployment` | Vertegenwoordigt een goedgekeurde koppeling tussen het LTI-platform en de applicatie. | `(issuer, client_id, deployment_id)` |
| `Course` | Identificeert de Brightspace-cursuscontext van waaruit de applicatie wordt gestart. | `(deployment_id, context_id)` |
| `UserAccount` | Identificeert een gebruiker binnen het LTI-platform dat de identiteit verstrekt. | `(lti_issuer, lti_sub)` |
| `CourseAccess` | Slaat een eerder geverifieerde, cursusgebonden applicatierol van een gebruiker op. | `(user_id, course_id)` |

: Brightspace-entiteiten voor identiteit en toegangsbeheer {#tbl:identity}

`UserAccount` gebruikt de issuser en LTI subject als technische indentificatie; namen zijn optionele attributen en email addressen worden niet gebruikt als primaire identificatiegegevens. `CourseAccess` heeft de applicatie rol, zoals `student` en `medewerker`, binnen een course, niet als universele gebruikerstype. Een gebruiker kan dus verschillende rollen hebben binnen verschillende courses. Medewerker rechten binnen de POC worden door zowel regisseur en docent gebruikt, zoals beschreven in hoofdstuk 5. Echter is een bestaande `CourseAccess` niet toereikend bewijs van de huidige authorisatie: alle beschermde requests moeten gecheckt worden tegen de gevalideerde identiteit, rol en course informatie van een geauthenticeerde sessie. Voor deze POC kan een request zonder gevalideerde coursecontext geen course actie authoriseren. De exacte mapping van Hanze Brightspace rollen naar de applicatie rollen moeten geverifieerd worden met de Brightspace engineers (NF-AUT-01/02).

Een normale LTI request geeft informatie over de initerende gebruiker, niet een een completelijst van studenten. Handmatig registreren van studenten door medewerkers zou een extra verificatie stap noodzakelijk maken. LTI Names and Role Provisioning Services (NRPS) is een mogelijk extentie, maar de beschikbaarheid en toegestaane scope binnen de Hanze is nog onbekend. De POC kan niet aannemen dat deze integratie al bestaat [@1edtechLtiImplementation; @d2lLtiAdvantage]. 
FN-DRO-05 vereist dat geautoriseerde medewerkers alle deelnemers aan een evenement kunnen inzien, inclusief studenten die gewoonlijk onder toezicht staan ​​van andere docenten. Het voorgestelde toegangsmodel op basis van cursussen ondersteunt deze vereiste door geautoriseerde medewerkers toegang te geven tot de deelnemerslijsten van evenementen binnen hun Brightspace-cursus. Dit ontwerp gaat ervan uit dat medewerkers die betrokken zijn bij een toetsing over de juiste toegangsrechten tot de betreffende cursus beschikken. Deze aanname moet in de Brightspace-omgeving worden gevalideerd.

## Configuratie van evenementen en de gemaakte planning

### Verantwoordelijkheid entiteiten

Het configuratie model is weergegeven in @fig:planning-erd. Een `Event` bevat de gedeelde regels voor het complete evenement. `EventDay` heeft een datum en een optionele lunch. `AvailabilityPeriod` bewaarde de tijdintervalen. `TimeSlot` en `NonRegistrationBlock` zijn de uitkomsten van een bevestigt generatie proces. 

![ERD for event configuration and generated schedule](assets/generated/planning_erd.png){#fig:planning-erd width=95%}

| Niveau | Gegevens of regels | Onderbouwing en beperkingen |
|---|---|---|
| `Event` | Generatiemodus, gewenst aantal tijdslots **of** uniforme tijdslotduur, standaardcapaciteit, adviserend minimumaantal studenten per groep, maximaal aantal opeenvolgende tijdslots, minimale en maximale duur van reguliere pauzes en strategie voor het verdelen van buffers. | Deze instellingen gelden voor alle dagen van het evenement, waardoor herhaalde invoer wordt beperkt. Afwijkende pauzeregels voor afzonderlijke dagen worden niet ondersteund. |
| `EventDay` | Datum van het evenement, optionele gewenste begintijd van de lunchpauze, lunchduur en maximaal toegestane verschuiving. | Per dag kan één optionele lunchpauze worden ingesteld. Het daadwerkelijke tijdstip wordt door de generator bepaald. |
| `AvailabilityPeriod` | Begin- en eindtijd van een beschikbaarheidsperiode. | Een dag kan meerdere beschikbaarheidsperiodes bevatten, waaronder periodes waarin uiteindelijk geen tijdslots worden ingepland. |
| `TimeSlot` | Definitieve begin- en eindtijd, daadwerkelijke maximumcapaciteit en eventuele handmatige blokkering. | Alleen deze tijdslots kunnen worden geselecteerd bij het maken van registraties. |
| `NonRegistrationBlock` | Definitieve begin- en eindtijd en het type (`kind`): `regular_break`, `lunch` of `buffer`. | Maakt onderscheid tussen ingeplande rustmomenten en resterende buffertijd die bijvoorbeeld voor uitloop kan worden gebruikt. |

: Planningsgegevens en verantwoordelijkheden {#tbl:h7-schedule-entities}

De `max_capacity` zit op zowel het `Event` als op `TimeSlot`. De evenement waarde wordt gebruikt voor de generatie. De tijdslot waarde is heet effectieve limit voor dat slot. Het veranderen van de default waarde mag niet stilzwijgend de bestaand capaciteiten overschrijven. De preciese workflow voor het aanpassen de van capaciteiten na registreren wordt afgehandeld door de geauthoriseerde management regels, niet door automatische regeneratie. De minimale groepgrote is optioneel (FN-ETM-04).

De planning beschrijft het evenement. Alleen de gegeven periodes worden gebruikt. Een docent kan met andere activiteiten bezig zijn tussen 2 periodes. Mocht er 2 periodes direct naast elkaar liggen, wordt gevraagd om deze samen te voegen. Ze worden niet automatisch samengevoegd, omdat duo docenten mogelijk verschillende tijdsblokken beoordelen. 

### Lunch, pauzes en buffers

`NonRegistrationBlock` zijn opgedeeld in 3 verschillende types met verschillende prioriteit:

1. Lunch; deze is optioneel, en bestaat maximaal een keer op een `EventDay`, heeft een vast tijdsduur, en start rond een geprefereerde starttijd met een verschuifbare range. Door de verschuifbare range op 0 te zetten, wordt de starttijd gefixeerd. De volledige lunch moet in een beschikbare periode passen. Mocht dit niet lukken, komt er een configuratie error ipv het inkorten of overslaan van de lunch. 
2. Pauzes geven rust tussen groupen van assesments. Een `Event` heeft een maximum aantal op volgende tijdslots een geprefereerde, minimum en maximum tijdsduur voor een pauze. Pauze mogen eerder komen indien dat leidt tot een betere distributie van tijdslots e.g. (2 tijdslots, pauze 2 tijdslots, lunch) heeft de voorkeur boven (3 tijdslots, pauze, 1 tijdslot, lunch) ondanks dat het maximum aantal tijdslots op 3 staat. Lunches tellen als een pauze, aan het einde van een beschikbaarheidsperiode is geen pauze. 
3. Buffer zijn rest periodes, die worden verdeelt tussen de tijdslots. Deze kunnen worden geconcentreerd of worden verdeelt op basis van een evenement optie. Buffer tellen niet als pauze. 

Voor de leesbaarheid van het planningsschema wordt gewerkt met 5 minuten blocken. Met als uitzondering buffer tijden. Deze simplificatie moet zorgen voor een leesbaarschema maar is niet een technische beperking opgelegt door PostgreSQL, Django of LTI. Een grote buffer is toegestaan, maar bij een grote fratie van een tijdslot komt er een waarschuwing. 

### Twee generatie modes

De interface ondersteunt we modes, beide geven een uniform tijdslotduur voor het gehele evenement:

- Vaste duur: De tijdsduur van een slot ligt vast en de generator maximaliseerd het aantal tijdslots.
- Vast aantal: Het aantal ligt vast en de tijd wordt gemaximaliseerd op 5 minuten intervals

De instelling werkt voor het hele evenement, niet per dag of tijdsblok. Bij twee gelijkwaardige kandidaten, prefereert de generator een gebalaceerd gebruik van dagen en pauzes. Het kan zijn dat en period niet gebruikt wordt, dit geeft een waarschuwing, maar geen validatie error. Tijdslotduur blijft uniform tijdens het evenement. De volgende prioriteit is voorgesteld:

1. Harde grenzen: beschikbaarheid, geen overlap, uniforme duur, lunch lengte en verschuifbare range, pauzes, max aan aansluitende tijdslots en 5 minuten intervals.
2. Doel van geselecteerde mode: aantal slots of tijdsduur. 
3. Voorkeuren: Enkel slot segmenten tussen pauzes, evenredige verdeling overdagen, dichtbij geprefereerde pauze en lunch momenten. 
4. Verdeel buffer tijd volgens geselecteerde strategie, geef waarschuwingen bij grote buffers of ongebruikte periodes. 

De prioriteit geeft de voorkeur voor een planbeleid. Hierbij moet gekeken worden naar de haalbaarheid. Sommige criteria kunnen conflicteren en er zal een laatste functie komen om een beslissing in gelijkspek te maken. Deze zal nog getest moeten worden. @fig:generator-flow laat een generatie en review proces zien. 

![Planning voorstel, validatie, review en bevestiging](assets/generated/generatieproces.png){#fig:generator-flow width=78%}

Een voorlopig schema is berekend. Medewerkers kunnen door het veranderen van instellingen een nieuw voorstel maken. Individuele tijdslots kunnen geblokt of weer beschikbaar gemaakt worden na het definitief maken van het schema. 
Dit kan het aantal beschikbare tijdslots onder het ingestelde aantal tijdslot doen zakken. Manueel creeeren, verwijderen en verplaatsen van tijdslots valt buiten de POC. Veranderingen in de planning vereisen een regeneratie van de planning. 

## Registraties en capaciteit managment

### Registraties

@fig:registration-erd toont de entiteiten die betrokken zijn bij het registreren van studenten voor een tijdslot. De entiteit `Registration` legt vast welke student zich voor welk tijdslot heeft geregistreerd en bij welk evenement deze registratie hoort.

![ERD voor regitraties en audit](assets/generated/registratie_erd.png){#fig:registration-erd width=95%}

Om te voorkomen dat een student zich meerdere keren voor hetzelfde evenement registreert (FN-SR-09), wordt de combinatie van `user_id` en `event_id` uniek gemaakt. Hoewel het bijbehorende evenement ook via de relaties van `TimeSlot`, `AvailabilityPeriod` en `EventDay` kan worden achterhaald, wordt `event_id` daarom rechtstreeks in `Registration` opgeslagen. Dit maakt het mogelijk de beperking op databaseniveau af te dwingen. Deze keuze introduceert wel redundantie: de applicatie moet controleren dat het gekozen tijdslot daadwerkelijk bij hetzelfde evenement hoort.

Een registratie heeft de status `active` of `cancelled`. Bij annulering wordt de bestaande registratie niet direct verwijderd, maar verandert de status naar `cancelled`. Wanneer een student zich later opnieuw mag inschrijven voor hetzelfde evenement, kan deze registratie opnieuw worden geactiveerd. Bij het wijzigen van een tijdslot wordt de bestaande registratie aangepast. Hierdoor blijft er maximaal één registratierecord per student per evenement bestaan.

Dit model is gericht op het vastleggen van de actuele registratiestatus. Eerdere tijdslotkeuzes worden niet afzonderlijk in Registration bewaard. Relevante gebruikershandelingen en administratieve wijzigingen worden waar vereist via de auditregistratie vastgelegd, rekening houdend met de geldende privacy- en bewaartermijnen.

### Gelijktijdigheidprotocol

Om de data consistentie te waarbrogen tijdens bewerkingen, gebruikt de POC een locking mechanisme. Elke operatie verkrijgt een rij lock op het corresponderende `Event` record voordat er mutaties worden gemaakt. 
Binnen een `transaction.atomic()`-transactie verifieerd de applicatie de authorisatie van de gebruiker. Hierbij worden checks gedaan op publicatie en registratie statussen, deadlines, het tijdslot, bestaande registraties en beschikbare capaciteit. Deze werkwijze voorkomt conflicterende regsitraties en dat registraties zijn geblokt tijdens het regenereren van de planning. Een bevestigde regeneratie mag bestaande registraties verwijderen. @fig:h7-registration-sequence illustreert het registratie proces [@djangoDocumentation].

![Sequentiediagram van een registratie of tijdslot wijziging](assets/generated/registratie_transactie.png){#fig:registration-sequence width=93%}

Het lock mechanisme werkt op een event level, ook voor request voor verschillende tijdslots. Dit is voor de POC makkelijker en simpeler te implementeren dan verschillende onafhankelijke locks. PostgreSQL regel locking geeft de vereiste coordinatie, als alle schrijfpaden gebruik maken van het zelfde protocol. `transaction.atomic()` alleen is niet toerijkend. 
Daarnaast moet een registratie uniek zijn, zodat er geen twee request door dezelfde student gemaakt kunnen worden. Voor deze scenario's worden testen gemaakt [@djangoDocumentation]. 

Voor de actie van studenten geldt een strikte maximum capaciteit op een tijdslot. Een medewerker kan hier bewust van afwijken na expliciete toestemming. Hiervoor wordt een registratie gedaan in `AuditEntry`. De applicatie maakt dus een onderscheid tussen een gewone registratie en een overschreiding door een medewerker (NF-BDI-01, NF-AUT-02). Op de capaciteit wordt dan ook geen globale regel toegepast. 

## Regeneratie van een bevestigd schema

### Keuze en operationele gevolgen

Geauthoriseerde medewerkers kunnen het bestaand schema regenereren, zelfs als studenten zich al geregistreerd hebben. Omdat regeneratie het aantal, de duur en de tijden van het slot kan veranderen, kunnen bestaande registratie niet bewaard blijven. 

Voor de aanpak hiervan zijn verschillende scenario's overwegen: het niet toestaan van regeneratie bij bestaande registraties, het automatisch overzetten van registraties en het vervangen van de bestaande planning en registraties. Hierbij is voor de laatste optie gekozen, zodat medewerkers het schema kunnen aanpassen, zonder de introductie van ingewikkelde logica om bestaande registratie te kunnen matchen aan de nieuwe tijdslots. Daarnaast is het wenselijk om eventueel een planning weg te kunnen gooien om met veranderde omstandigheden rekenning te houden. 

Het grootste nadeel is het verlies van bestaande registraties. Om ongewenste effecten uit te sluiten, worden registratie uitgezet tijdens het regenereren. Daarnaast is er expliciete bevestiging nodig om het bestaande schema weg te gooien. Het vervangen is een enkele database transactie te voorkomen van een gedeeltelijke upgeupdate database. 



![Sequentiediagram regeneratie van het schema met registratie stop](assets/generated/h7_regeneratie.png){#fig:regeneration-sequence width=94%}

![regeneratie procedure](assets/generated/regeneratiestatus.png){#fig:h7-regeneration-state width=72%}

### Audit en verwijderings gedrag

## Databaseontwerp

### Data-integriteit en validatieregels

## Registratielogica en gegevensconsistentie

## Gegevensverwerking en privacy
