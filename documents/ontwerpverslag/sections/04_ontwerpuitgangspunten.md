# Ontwerpuitgangspunten

Dit hoofdstuk legt de uitgangspunten en randvoorwaarden vast voor de Sign-Up Tool. Het ontwerp is gebaseerd op de bevindingen en requirements uit het analyseverslag. Het doel van dit hoofdstuk is deze bevindingen te vertalen naar een samenhangende basis voor het functioneel ontwerp, de technische architectuur en de POC.

## Relevante requirements

De requirements uit de analysefase vormen de basis voor het ontwerp. De MoSCoW-prioritering (Must have, Should have, Could have, Won't have) maakt onderscheid tussen essentiële functionaliteit en functionaliteit die later geïmplementeerd kan worden [@clegg1994]. Het ontwerp behandelt de Must-requirements en neemt daarnaast de Should-requirements mee die de registratieworkflow ondersteunen.

De belangrijkste functionele requirements (FN) en niet-functionele requirements (NF) voor het ontwerp staan in @tbl:ontwerp-requirements.

| Categorie | Requirements | Ontwerpconsequenties |
|---|---|---|
| Evenementbeheer | FN-ETM-01 t/m FN-ETM-04 | Evenementen, tijdslots en capaciteit moeten configureerbaar zijn. |
| Studentregistratie | FN-SR-01, FN-SR-05, FN-SR-09 | Studenten moeten zich kunnen registreren en hun eigen registratie kunnen bekijken. Dubbele registraties moeten worden voorkomen. |
| Functionaliteit voor medewerkers | FN-DRO-02, FN-DRO-04, FN-DRO-05 | Geautoriseerde medewerkers moeten evenementen kunnen configureren en deelnemersoverzichten kunnen bekijken. |
| Coursecontext en overzichten | FN-CON-01, FN-EXP-01, FN-EXP-04 | Evenementen moeten aan een course gekoppeld zijn en deelnemersgegevens mogen alleen toegankelijk zijn voor geautoriseerde gebruikers. |
| Privacy en beveiliging | NF-PS-01, NF-PS-02, NF-PS-03, NF-PS-07, NF-PS-08 | Persoonsgegevens moeten worden geminimaliseerd en toegang moet worden beperkt op basis van bevoegdheden. |
| Architectuur en integratie | NF-MA-01, NF-MA-04 (maatwerk), NF-INT-01, NF-INT-02 | De applicatie moet onderhoudbaar zijn en geïntegreerd kunnen worden met Brightspace. |
| Authenticatie en betrouwbaarheid | NF-AUT-01, NF-AUT-02, NF-BDI-01 | Authenticatie, autorisatie en gelijktijdige registraties moeten betrouwbaar worden afgehandeld. |

: Overzicht van relevante requirements {#tbl:ontwerp-requirements}

Het complete overzicht van requirements, bronnen en prioritering staat in het analyseverslag. Dit ontwerpverslag legt vast hoe deze requirements worden toegepast, zonder alles uit het analyseverslag te herhalen.

## Functionele en niet-functionele ontwerpdoelen

### Functionele doelstellingen

Het functionele ontwerp richt zich op het vervangen van de huidige workaround met de Brightspace Group-tool. Het doel is een registratieproces waarin studenten zich zelfstandig kunnen inschrijven en docenten en regisseurs evenementen en registraties kunnen beheren. De huidige situatie staat beschreven in het analyseverslag. Hoofdstuk 5 werkt de functionaliteiten, gebruikersscenario's en uitzonderingen verder uit.


### Niet-functionele doelstellingen

De belangrijkste niet-functionele ontwerpdoelen zijn privacy, beveiliging, betrouwbaarheid en onderhoudbaarheid. Deze doelen bepalen de technische keuzes en vormen de basis voor de ontwerpprincipes verderop in dit hoofdstuk.

## Technische en organisatorische randvoorwaarden

### Brightspace-integratie

Brightspace is het Learning Management System (LMS) van de Hanze. De Sign-Up Tool moet daarom toegankelijk zijn vanuit de relevante Brightspace-course (NF-INT-01).

Learning Tools Interoperability (LTI) 1.3 is geselecteerd als integratiemechanisme. Deze standaard ondersteunt beveiligde uitwisseling van gebruikersidentiteit, rollen en coursecontext tussen het LMS en een externe tool [@1edtechLtiImplementation]. De voorkeur gaat uit naar een geïntegreerde interface binnen Brightspace. Hoofdstuk 6 beschrijft de technische inrichting van deze integratie.

### Technische architectuur

De Sign-Up Tool gebruikt Django, PostgreSQL en server-rendered templates in HyperText Markup Language (HTML). Django biedt functionaliteit voor het afhandelen van requests, templates, datamodellen en databasetransacties [@djangoDocumentation].

Voor de gebruikersinterface (user interface, UI) gebruikt de tool Brightspace UI Web Components, zodat deze consistent en herkenbaar blijft [@brightspaceUiCore].

De tool gebruikt een gelaagde architectuur, met een scheiding tussen presentatie, applicatie en data. Deze scheiding sluit aan bij de architectuurkaders van de Hanze [@hanze2026applicatiekader, pp. 9-10]. Hoofdstuk 6 onderbouwt de technische keuzes verder.

De Brightspace-integratie is gescheiden van de kernlogica. Dit maakt ontwikkeling en testen met een gesimuleerde LTI-context mogelijk, mocht er geen Brightspace-testomgeving beschikbaar zijn.

## Ontwerpprincipes

De volgende principes vormen de basis voor het ontwerp:

1. Scheiding van verantwoordelijkheden

   Presentatie, logica en data hebben ieder eigen verantwoordelijkheden, in lijn met de architectuurkaders van de Hanze [@hanze2026applicatiekader, pp. 9-10].

2. Course-based toegang

   Evenementen behoren tot een specifieke Brightspace-context. Studenten, docenten en regisseurs hebben alleen toegang tot de functionaliteit en informatie die relevant is voor hun toegestane context (FN-CON-01, NF-AUT-02).

3. Privacy en security by design

   De tool verwerkt alleen gegevens die nodig zijn voor registratie en evenementbeheer en dwingt autorisatie zelf af. Assessmentresultaten maken geen deel uit van de tool (NF-PS-01, NF-PS-03, NF-PS-07).

4. Data-integriteit

   De applicatie moet de consistentie van registraties waarborgen. Ze voorkomt dubbele registraties en onbedoelde capaciteitsoverschrijdingen. Bewuste overschrijdingen door een docent vereisen bevestiging en worden apart gelogd (NF-BDI-01).

5. Configureerbaar registratieproces

   Evenementplanning ondersteunt meerdere beschikbaarheidsperiodes, tijdslotduur, capaciteit en pauzes. Het ontwerp vermijdt afhankelijkheden die specifiek zijn voor Verpleegkunde, maar een bredere inzet binnen de Hanze blijft buiten de scope.

6. Iteratieve ontwikkeling en validatie

   De implementatie begint met de kernregistratieflow. De prioriteit van de requirements, de beschikbare tijd en de technische haalbaarheid bepalen welke aanvullende functionaliteit wordt geselecteerd. Functionaliteit die niet geïmplementeerd of gevalideerd kan worden, wordt gedocumenteerd als beperking.