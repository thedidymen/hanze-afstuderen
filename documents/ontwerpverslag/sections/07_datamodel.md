# Datamodel en gegevensverwerking

Dit hoofdstuk beschrijft het voorgestelde domeinmodel, de relationele structuur en de dataregels voor de POC van de Sign-Up Tool. Het vertaalt de requirements uit de analyse en de workflows uit het functioneel ontwerp (hoofdstuk 5) naar een model dat met Django en PostgreSQL kan worden geïmplementeerd (hoofdstuk 6). Het model beschrijft de coursecontext, evenementenplanning, registraties en autorisatiegegevens. Beoordelingen en resultaten vallen hier expliciet buiten (NF-PS-03).

Uit de requirements volgen de behoeften aan configureerbare tijdslots, pauzes, registraties, deelnemersoverzichten, privacy en gelijktijdig gebruik (FN-ETM-03/04/06, FN-SR-01/05/09, FN-DRO-02/05, NF-PS-01/02/08 en NF-BDI-01). Meer gedetailleerde regels rond lunch, pauzeverdeling, resttijd en het opnieuw plannen van het schema zijn ontwerpbeslissingen die tijdens de uitwerking van dit hoofdstuk zijn gemaakt.

## Domeinmodel en scheiding van verantwoordelijkheden

Het domeinmodel bestaat uit vier gerelateerde gebieden:
1. Identiteit en coursecontext van Brightspace
2. Configuratie van evenementen en de gemaakte planning
3. Registraties en capaciteitsmanagement
4. Auditeerbare administratieve acties

@fig:domain-overview laat de relaties op conceptueel niveau zien, zonder kolomnamen. De drie kleinere relatiediagrammen geven meer detail. Voor de leesbaarheid tonen ze herhaalde entiteiten, zoals `Event`, alleen met de relevante velden. Samen vormen ze één model.

![Conceptueel overzicht van het domeinmodel van de Sign-Up Tool](assets/generated/domeinoverzicht.png){#fig:domain-overview width=90%}

Binnen de POC behoort een `Event` tot een `Course`. Het evenement heeft één of meer `EventDay`-records. Elke dag kan meerdere `AvailabilityPeriod`-records bevatten. De planningsservice vertaalt deze gegevens naar `TimeSlot` en `NonRegistrationBlock`. Een `Registration` verwijst naar een tijdslot en niet naar een pauze of buffer. Dit scheidt de configuratie van een evenement, de planning en de registraties van studenten.

### Alternatieven

Als alternatief is overwogen om alle planningsitems op te slaan als één generiek blok met een typeveld. Een generiek blok zou de chronologische weergave vereenvoudigen, maar mengt ook verschillende regels. Alleen registratietijdslots hebben een capaciteit en registraties; lunch, pauzes en buffers hebben die niet. In het gekozen ontwerp blijven `TimeSlot` en `NonRegistrationBlock` gescheiden entiteiten. De interface kan nog steeds een tijdlijn maken door de gegevens te combineren.

Op dezelfde manier zijn `EventDay` en `AvailabilityPeriod` niet samengevoegd. De eerste vertegenwoordigt de kalenderdag met de lunchvoorkeuren, terwijl de laatste de eigenlijke beschikbaarheidsperiodes beschrijft. Op één dag kunnen meerdere periodes voorkomen, bijvoorbeeld 09:00–12:00 en 14:00–17:00, zonder het tussenliggende gat als lunch of pauze weer te geven.

## Brightspace-context, identiteit en toegang

Het entity-relationshipdiagram (ERD) in @fig:context-erd toont de entiteiten die de Sign-Up Tool verbinden met de geauthenticeerde coursecontext. Het ontwerp gebruikt `LtiDeployment`, `Course`, `UserAccount` en `CourseAccess`, in plaats van het volledige organisatie- of inschrijvingsmodel van Brightspace te dupliceren. @tbl:identity geeft een korte toelichting.

![ERD voor LTI-identiteit en coursegebaseerde toegang](assets/generated/context_erd.png){#fig:context-erd width=90%}

De LTI 1.3-specificatie gebruikt `deployment_id` als identificatie van een specifieke integratie tussen platform en tool. Dit gegeven is verplicht in LTI-berichten, maar de standaard vereist geen aparte databasetabel `LtiDeployment`. Het lokaal vastleggen ervan is een bewuste ontwerpkeuze om de integratieconfiguratie te scheiden van courses en evenementen. Voor de eenvoudige opzet van de POC zou een configuratie-instelling volstaan, maar een tabel maakt de relatie expliciet en ondersteunt toekomstige uitbreiding. Elke course verwijst via een foreign key naar een `LtiDeployment`. Daarnaast vormt de combinatie van `deployment_id` en `context_id` een unieke identificatie voor een course binnen de applicatie. Dit volgt uit de LTI 1.3-specificatie, die vereist dat contextidentificaties uniek zijn binnen een deployment, maar niet garandeert dat ze tussen deployments uniek zijn [@1edtechLtiImplementation; @d2lLtiAdvantage].

| Entiteit | Verantwoordelijkheid | Voorgestelde identificatie |
|---|---|---|
| `LtiDeployment` | Vertegenwoordigt een goedgekeurde koppeling tussen het LTI-platform en de applicatie. | `(issuer, client_id, deployment_id)` |
| `Course` | Identificeert de Brightspace-cursuscontext van waaruit de applicatie wordt gestart. | `(deployment_id, context_id)` |
| `UserAccount` | Identificeert een gebruiker binnen het LTI-platform dat de identiteit verstrekt. | `(lti_issuer, lti_sub)` |
| `CourseAccess` | Slaat een eerder geverifieerde, cursusgebonden applicatierol van een gebruiker op. | `(user_id, course_id)` |

: Brightspace-entiteiten voor identiteit en toegangsbeheer {#tbl:identity}

`UserAccount` gebruikt de issuer en het LTI-subject als technische identificatie. Namen zijn optionele attributen en e-mailadressen dienen niet als primaire identificatiegegevens. `CourseAccess` legt de applicatierol, zoals `student` of `medewerker`, vast binnen een course en niet als universeel gebruikerstype. Een gebruiker kan dus verschillende rollen hebben binnen verschillende courses. Binnen de POC gebruiken docenten en regisseurs dezelfde medewerkersrechten, zoals beschreven in hoofdstuk 5. Een bestaande `CourseAccess` is echter geen voldoende bewijs van de actuele autorisatie: bij beschermde requests controleert de applicatie de gevalideerde identiteit, rol en coursecontext van de geauthenticeerde sessie. Een request zonder gevalideerde coursecontext kan binnen deze POC geen courseactie autoriseren. De exacte vertaling van Hanze Brightspace-rollen naar applicatierollen moet met de Brightspace-engineers worden geverifieerd (NF-AUT-01/02).

Een normale LTI-launch geeft informatie over de gebruiker die de tool opent, maar geen volledige lijst van studenten. Voor het handmatig registreren van studenten die de tool nog niet hebben gebruikt, is daarom een extra verificatiestap nodig. NRPS is een mogelijke uitbreiding, maar de beschikbaarheid en toegestane scope binnen de Hanze zijn nog onbekend. De POC kan er niet van uitgaan dat deze integratie al beschikbaar is [@1edtechLtiImplementation; @d2lLtiAdvantage].
FN-DRO-05 vereist dat geautoriseerde medewerkers alle deelnemers aan een evenement kunnen inzien, inclusief studenten die normaal door andere docenten worden begeleid. Het voorgestelde coursegebaseerde toegangsmodel ondersteunt dit door medewerkers toegang te geven tot deelnemerslijsten van evenementen binnen hun Brightspace-course. Dit ontwerp gaat ervan uit dat medewerkers die betrokken zijn bij een assessment de juiste toegangsrechten voor die course hebben. Deze aanname moet in de Brightspace-omgeving worden gevalideerd.

## Configuratie van evenementen en de gemaakte planning

### Verantwoordelijkheden van entiteiten

Het configuratiemodel staat in @fig:planning-erd. Een `Event` bevat de gedeelde regels voor het volledige evenement. `EventDay` bevat de datum en een optionele lunchconfiguratie. `AvailabilityPeriod` bewaart de tijdsintervallen. `TimeSlot` en `NonRegistrationBlock` zijn de uitkomsten van een bevestigd generatieproces.

![ERD voor evenementconfiguratie en gegenereerde planning](assets/generated/planning_erd.png){#fig:planning-erd width=95%}

| Niveau | Gegevens of regels | Onderbouwing en beperkingen |
|---|---|---|
| `Event` | Generatiemodus, gewenst aantal tijdslots of uniforme tijdslotduur, standaardcapaciteit, adviserend minimumaantal studenten per groep, maximaal aantal opeenvolgende tijdslots, minimale en maximale duur van reguliere pauzes en strategie voor het verdelen van buffers. | Deze instellingen gelden voor alle dagen van het evenement, waardoor herhaalde invoer wordt beperkt. Afwijkende pauzeregels voor afzonderlijke dagen worden niet ondersteund. |
| `EventDay` | Datum van het evenement, optionele gewenste begintijd van de lunchpauze, lunchduur en maximaal toegestane verschuiving. | Per dag kan één optionele lunchpauze worden ingesteld. Het daadwerkelijke tijdstip wordt door de generator bepaald. |
| `AvailabilityPeriod` | Begin- en eindtijd van een beschikbaarheidsperiode. | Een dag kan meerdere beschikbaarheidsperiodes bevatten, waaronder periodes waarin uiteindelijk geen tijdslots worden ingepland. |
| `TimeSlot` | Definitieve begin- en eindtijd, daadwerkelijke maximumcapaciteit en eventuele handmatige blokkering. | Alleen deze tijdslots kunnen worden geselecteerd bij het maken van registraties. |
| `NonRegistrationBlock` | Definitieve begin- en eindtijd en het type (`kind`): `regular_break`, `lunch` of `buffer`. | Maakt onderscheid tussen ingeplande rustmomenten en resterende buffertijd die bijvoorbeeld voor uitloop kan worden gebruikt. |

: Planningsgegevens en verantwoordelijkheden {#tbl:h7-schedule-entities}

De default_max_capacity op Event bepaalt de standaardcapaciteit tijdens het genereren. De max_capacity op TimeSlot is de effectieve limiet voor het betreffende tijdslot. De waarde van het evenement wordt gebruikt tijdens het genereren. De waarde van het tijdslot is de effectieve limiet voor dat slot. Het wijzigen van de standaardwaarde mag de bestaande capaciteiten niet stilzwijgend overschrijven. De precieze werkwijze voor het aanpassen van capaciteiten nadat registraties bestaan, valt onder de geautoriseerde beheerregels en niet onder automatische regeneratie. De minimale groepsgrootte is optioneel (FN-ETM-04).

De planning beschrijft alleen de opgegeven beschikbaarheidsperiodes. Een docent kan tussen twee periodes andere activiteiten hebben. Als twee periodes direct op elkaar aansluiten, vraagt de applicatie of ze samengevoegd moeten worden. Ze worden niet automatisch samengevoegd, omdat verschillende docenten mogelijk verschillende tijdsblokken beoordelen.

### Lunch, pauzes en buffers

`NonRegistrationBlock` kent drie typen met verschillende functies:

1. Lunch: deze is optioneel en komt maximaal één keer per `EventDay` voor. De lunch heeft een vaste duur en begint rond een voorkeurstijd, binnen een instelbare verschuiving. Door de verschuiving op 0 te zetten, ligt de begintijd vast. De volledige lunch moet binnen één beschikbaarheidsperiode passen. Als dit niet lukt, geeft de applicatie een configuratiefout in plaats van de lunch in te korten of over te slaan.
2. Pauzes geven rust tussen groepen assessments. Een `Event` heeft een maximumaantal opeenvolgende tijdslots en een voorkeursduur, minimumduur en maximumduur voor een pauze. Pauzes mogen eerder komen als dit tijdslots beter verdeelt. Bijvoorbeeld: twee tijdslots, een pauze en twee tijdslots hebben de voorkeur boven drie tijdslots, een pauze en één tijdslot, ook als het maximum op drie staat. Lunch telt mee als pauze. Aan het einde van een beschikbaarheidsperiode is geen verplichte pauze.
3. Buffers zijn resterende periodes die tussen tijdslots worden verdeeld. Ze kunnen geconcentreerd of verspreid worden volgens een instelling op evenementniveau. Buffers tellen niet mee als pauze.

Voor de leesbaarheid van het planningsschema werkt de generator met blokken van vijf minuten, met uitzondering van buffertijden. Deze vereenvoudiging moet zorgen voor een leesbaar schema, maar is geen technische beperking van PostgreSQL, Django of LTI. Een grote buffer is toegestaan, maar bij een grote verhouding tot de tijdslotduur toont de applicatie een waarschuwing.

### Twee generatiemodi

De interface ondersteunt twee modi. Beide leveren een uniforme tijdslotduur op voor het gehele evenement:

- Vaste duur: de tijdsduur van een slot ligt vast en de generator maximaliseert het aantal tijdslots.
- Vast aantal: het aantal tijdslots ligt vast en de generator maximaliseert de duur per slot in stappen van vijf minuten.

De instelling geldt voor het hele evenement, niet per dag of beschikbaarheidsperiode. Bij gelijkwaardige kandidaten geeft de generator de voorkeur aan een evenwichtige verdeling over dagen en pauzes. Het kan voorkomen dat een periode ongebruikt blijft. Dit levert een waarschuwing op, maar geen validatiefout. De tijdslotduur blijft uniform binnen het evenement. De volgende prioriteit is voorgesteld:

1. Harde grenzen: beschikbaarheid, geen overlap, uniforme duur, lunchduur en toegestane verschuiving, pauzes, maximaal aantal opeenvolgende tijdslots en stappen van vijf minuten.
2. Doel van de geselecteerde modus: aantal tijdslots of tijdslotduur.
3. Voorkeuren: zo min mogelijk losse tijdslots tussen pauzes, evenredige verdeling over dagen en zo dicht mogelijk bij de gewenste pauze- en lunchmomenten.
4. Verdeel de buffertijd volgens de geselecteerde strategie en geef waarschuwingen bij grote buffers of ongebruikte periodes.

Deze prioriteit vormt het uitgangspunt voor het planningsbeleid. De haalbaarheid moet nog worden onderzocht. Sommige criteria kunnen conflicteren. Daarom moet nog worden bepaald hoe de generator tussen gelijkwaardige oplossingen kiest. Dit wordt tijdens de realisatie getest. @fig:generator-flow laat het generatie- en reviewproces zien.

![Planningsvoorstel, validatie, review en bevestiging](assets/generated/generatieproces.png){#fig:generator-flow width=78%}

De generator berekent een voorlopig schema. Medewerkers kunnen de instellingen aanpassen en een nieuw voorstel maken. Na bevestiging van het schema kunnen zij individuele tijdslots zonder actieve registraties blokkeren of weer beschikbaar maken.
Dit kan het aantal beschikbare tijdslots onder het ingestelde aantal brengen. Handmatig tijdslots aanmaken, verwijderen of verplaatsen valt buiten de POC. Veranderingen in de planning zelf vereisen regeneratie.

## Registraties en capaciteitsmanagement

### Registraties

@fig:registration-erd toont de entiteiten die betrokken zijn bij het registreren van studenten voor een tijdslot. De entiteit `Registration` legt vast welke student zich voor welk tijdslot heeft geregistreerd en bij welk evenement deze registratie hoort.

![ERD voor registraties en audit](assets/generated/registratie_erd.png){#fig:registration-erd width=95%}

Om te voorkomen dat een student zich meerdere keren voor hetzelfde evenement registreert (FN-SR-09), wordt de combinatie van `user_id` en `event_id` uniek gemaakt. Hoewel het bijbehorende evenement ook via de relaties van `TimeSlot`, `AvailabilityPeriod` en `EventDay` kan worden achterhaald, wordt `event_id` daarom rechtstreeks in `Registration` opgeslagen. Dit maakt het mogelijk de beperking op databaseniveau af te dwingen. Deze keuze introduceert wel redundantie: de applicatie moet controleren dat het gekozen tijdslot daadwerkelijk bij hetzelfde evenement hoort.

Een registratie heeft de status `active` of `cancelled`. Bij annulering wordt de bestaande registratie niet direct verwijderd, maar verandert de status naar `cancelled`. Wanneer een student zich later opnieuw mag inschrijven voor hetzelfde evenement, kan deze registratie opnieuw worden geactiveerd. Bij het wijzigen van een tijdslot wordt de bestaande registratie aangepast. Hierdoor blijft er maximaal één registratierecord per student per evenement bestaan.

Dit model richt zich op het vastleggen van de actuele registratiestatus. Eerdere tijdslotkeuzes worden niet afzonderlijk in `Registration` bewaard. Relevante gebruikershandelingen en administratieve wijzigingen worden waar vereist in de auditregistratie vastgelegd, rekening houdend met de geldende privacy- en bewaartermijnen.

### Gelijktijdigheidsprotocol

Om de dataconsistentie te waarborgen bij gelijktijdige bewerkingen, gebruikt de POC een vergrendelingsmechanisme. Elke operatie verkrijgt een rijvergrendeling op het bijbehorende `Event`-record voordat gegevens worden gewijzigd.
Binnen een `transaction.atomic()`-transactie controleert de applicatie de autorisatie van de gebruiker. Daarbij controleert ze de publicatie- en registratiestatus, deadlines, bestaande registraties en, indien van toepassing, het gekozen tijdslot en de beschikbare capaciteit. Deze werkwijze voorkomt conflicterende registraties en zorgt dat reguliere registratiehandelingen worden geblokkeerd tijdens het regenereren van de planning. Een bevestigde regeneratie mag bestaande registraties verwijderen. @fig:registration-sequence illustreert het registratieproces [@djangoDocumentation].

![Sequentiediagram van registreren, wijzigen of annuleren](assets/generated/registratietransactie.png){#fig:registration-sequence width=93%}

Het vergrendelingsmechanisme werkt op evenementniveau, ook voor aanvragen voor verschillende tijdslots. Dit is voor de POC eenvoudiger te implementeren dan verschillende onafhankelijke vergrendelingen. PostgreSQL-rijvergrendeling zorgt voor de vereiste coördinatie, mits alle schrijfpaden hetzelfde protocol gebruiken. `transaction.atomic()` alleen is niet voldoende.
Daarnaast voorkomt de unieke registratieconstraint dat dezelfde student meerdere registratierecords voor één evenement krijgt. Voor deze scenario's worden tests gemaakt [@djangoDocumentation].

Voor studenten geldt een strikte maximumcapaciteit per tijdslot. Een medewerker kan hier bewust van afwijken na expliciete bevestiging. De applicatie legt dit vast in `AuditEntry`. Ze maakt dus onderscheid tussen een gewone registratie en een capaciteitsoverschrijding door een medewerker (NF-BDI-01, NF-AUT-02). Daarom wordt geen algemene databaseconstraint op de bezetting toegepast.

## Regeneratie van een bevestigd schema

### Keuze en operationele gevolgen

Geautoriseerde medewerkers kunnen een bestaand schema regenereren, zelfs als studenten zich al geregistreerd hebben. Omdat regeneratie het aantal, de duur en de tijden van de tijdslots kan veranderen, worden bestaande registraties niet behouden.

Voor de aanpak hiervan zijn verschillende scenario's overwogen: het niet toestaan van regeneratie bij bestaande registraties, het automatisch overzetten van registraties en het vervangen van de bestaande planning en registraties. Hierbij is voor de laatste optie gekozen, zodat medewerkers het schema kunnen aanpassen zonder ingewikkelde logica te introduceren om bestaande registraties aan nieuwe tijdslots te koppelen. Daarnaast is het wenselijk om een planning volledig te kunnen vervangen wanneer omstandigheden veranderen.

Het grootste nadeel is het verlies van bestaande registraties. Om ongewenste wijzigingen te voorkomen, worden registratiehandelingen tijdelijk geblokkeerd tijdens het regenereren. Daarnaast is expliciete bevestiging nodig voordat het bestaande schema wordt vervangen. De vervanging wordt uitgevoerd binnen één databasetransactie om te voorkomen dat de database gedeeltelijk wordt bijgewerkt.

@fig:regeneration-sequence laat de belangrijkste acties zien in een sequentiediagram. @fig:regeneration-state toont in een toestandsdiagram wat er gebeurt wanneer de procedure wordt voltooid, geannuleerd of onderbroken. Tijdens de preview van het nieuwe schema blijven het oude schema en de bestaande registraties intact.

![Sequentiediagram van de regeneratie van het schema met registratieblokkade](assets/generated/regeneratie.png){#fig:regeneration-sequence width=94%}

![Toestandsdiagram van de regeneratieprocedure](assets/generated/regeneratiestatus.png){#fig:regeneration-state width=72%}

De beoogde procedure is als volgt:

1. Start: Controleer de bevoegdheden van de medewerker en vergrendel het evenement binnen een korte databasetransactie om de registratieblokkade te activeren. Registraties die vóór het activeren van de blokkade zijn afgerond, maken deel uit van de bestaande planning. Vanaf dit moment zijn nieuwe registraties, wijzigingen en annuleringen geblokkeerd.

2. Review: Bereken en toon mogelijke nieuwe schema's zonder de huidige planning te wijzigen. Toon het aantal registraties dat verloren gaat bij het vervangen van het schema.

3. Bevestiging: Toon duidelijk welke registraties verloren gaan en vraag om expliciete bevestiging. Controleer opnieuw de bevoegdheden van de medewerker, het eigenaarschap van de procedure en de geldigheid van het gegenereerde schema.

4. Commit: Vergrendel het evenement opnieuw en controleer of de regeneratieprocedure nog steeds geldig is. Leg de administratieve actie vast, inclusief het aantal getroffen registraties. Verwijder de bestaande registraties en het oude schema en sla het nieuwe schema op. Verhoog als laatste de schemarevisie en hef de registratieblokkade op. Alle wijzigingen vinden plaats binnen één atomaire databasetransactie. Als deze transactie mislukt, blijven het oorspronkelijke schema en de registraties intact.

5. Annuleren of herstellen: Bij annulering blijven het oorspronkelijke schema en de registraties behouden en wordt de registratieblokkade opgeheven. Een onderbroken sessie mag het evenement niet onbeperkt geblokkeerd laten. Wanneer de procedure verloopt, moet gecontroleerd herstel mogelijk zijn. Een verouderd bevestigingstoken mag geen nieuwere procedure vervangen.

Statusovergangen zijn niet vanzelfsprekend vrij van gelijktijdigheidsproblemen. Normale registratiehandelingen en de (re)generatie van een planning moeten daarom hetzelfde vergrendelingsmechanisme gebruiken. Tijdens de preview worden geen destructieve acties uitgevoerd. Een mislukte commit kan ervoor zorgen dat de registratieblokkade actief blijft. Het herstellen van de toegang is daarom een afzonderlijke, gecontroleerde handeling en gebeurt niet automatisch na een mislukte commit.

### Audit en verwijdergedrag

`AuditEntry` bewaart relevante administratieve handelingen, waaronder capaciteitsoverschrijdingen en destructieve regeneratie. De auditregistratie van een regeneratie bewaart, voor zover toegestaan, het account van de medewerker, het evenement, het tijdstip, de oude en nieuwe instellingen en het aantal verwijderde registraties. Hiervoor hoeft niet het volledige rooster te worden gekopieerd, maar het moet wel duidelijk blijven dat de regeneratie heeft plaatsgevonden. De auditregistratie is niet afhankelijk van verwijderde registraties of tijdslots en blijft dus bestaan nadat de planning is vervangen. Tijdslots met registraties zijn beschermd tegen verwijdering. Het vervangen van tijdslots is alleen toegestaan via een geautoriseerde handeling van een medewerker. Auditgegevens worden bewaard volgens de geldende regels binnen de Hanze (NF-PS-09, NF-BDI-03).

## Data-integriteit en validatieregels

De database en de applicatieservices delen de verantwoordelijkheid voor het behouden van de data-integriteit. Databaseconstraints bewaken structurele regels, zoals unieke identificaties, geldige verwijzingen en positieve capaciteiten. Regels die afhangen van de actuele toestand van het evenement, zoals deadlines, beschikbare capaciteit en autorisatie, controleert de applicatie.

Deze scheiding zorgt ervoor dat de database de basisintegriteit onafhankelijk van de applicatielogica bewaakt, terwijl de services complexere bedrijfsregels afhandelen. @tbl:h7-integrity vat samen hoe deze verantwoordelijkheden zijn verdeeld.

| Integriteitsregel | Handhaving |
|---|---|
| Unieke identificatie van LTI-deployments, cursussen, gebruikers en cursustoegang | Databaseconstraints (`UNIQUE`) op de bijbehorende identificatievelden |
| Eén registratierecord per student per evenement (FN-SR-09) | Databaseconstraint `UNIQUE(user_id, event_id)` |
| Geldige tijdsperiodes en positieve capaciteiten | Databaseconstraints (`CHECK`) |
| Registratie behoort tot het juiste evenement | Validatie door de applicatie |
| Geen overlappende tijdslots, pauzes of buffers | Validatie door de planningsservice vóór het opslaan |
| Correcte tijdslotduur, plaatsing van lunchpauzes en pauzeregels | Validatie door de planningsservice |
| Capaciteitslimieten en gelijktijdige registraties (NF-BDI-01) | Registratieservice met databasetransacties en vergrendeling op evenementniveau |
| Registratiebeperkingen tijdens regeneratie | Controle van de registratieblokkade door de applicatie, binnen de gedeelde evenementvergrendeling |

: Regels voor gegevensintegriteit {#tbl:h7-integrity}

De gekozen oplossing gebruikt databaseconstraints naast transactionele controles in de applicatie. Django biedt hiervoor mechanismen zoals `UniqueConstraint`, `CheckConstraint`, `transaction.atomic()` en `select_for_update()` [@djangoDocumentation].

De gedetailleerde planningsregels, registratietransacties en regeneratieprocedures zijn beschreven in de betreffende onderdelen van dit hoofdstuk. Tijdslots en registratiedeadlines worden opgeslagen als tijdzonebewuste tijdstippen. Hierdoor kunnen tijdstippen consistent worden vergeleken, ook bij de overgang tussen zomer- en wintertijd.

## Gegevensverwerking en privacy

Een gevalideerde LTI 1.3-launch levert de identiteit van de aangemelde gebruiker, de rolinformatie en de relevante Brightspace-coursecontext. De applicatie gebruikt deze gegevens om lokale `UserAccount`-, `Course`- en `CourseAccess`-records bij te houden. Alleen persoonsgegevens die noodzakelijk zijn voor de registratie van evenementen en het beheer door medewerkers worden opgeslagen. Dit sluit aan bij het beginsel van minimale gegevensverwerking uit artikel 5, lid 1, onder c, van de Algemene verordening gegevensbescherming (AVG) [@collegebundel2025; @avg2016] en requirement NF-PS-01.

Studenten kunnen hun eigen registraties en de beschikbaarheid van tijdslots bekijken, maar niet de identiteit van andere deelnemers. Geautoriseerde medewerkers kunnen deelnemerslijsten inzien binnen de coursecontext waarvoor zij bevoegd zijn. Deze beperkingen volgen uit NF-PS-02 en NF-PS-08 en ondersteunen het principe van gegevensbescherming door ontwerp en standaardinstellingen uit artikel 25 van de AVG [@collegebundel2025; @avg2016]. De applicatie slaat geen beoordelingsresultaten op (NF-PS-03). Eventuele exports moeten aan dezelfde autorisatie- en dataminimalisatieregels voldoen (FN-EXP-04).

Registratiegegevens en auditinformatie worden niet langer bewaard dan noodzakelijk, overeenkomstig het principe van opslagbeperking uit artikel 5, lid 1, onder e, van de AVG [@collegebundel2025; @avg2016]. De exacte bewaartermijnen en verwijderprocedures moet de Hanze nog vaststellen (NF-PS-09). Voordat echte studentgegevens worden verwerkt, moet de vereiste privacyquickscan worden uitgevoerd (NF-PS-05). Tot die tijd kan de POC worden getest met synthetische gegevens.
