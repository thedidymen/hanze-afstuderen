Docenten en regisseurs mogen evenementen aanmaken en stellen de beschikbaarheidsperiodes vast voor één of meerdere dagen. De tool verdeelt deze periodes in tijdslots met een configureerbare duur en capaciteit.

Het planningsproces ondersteunt pauzes en optionele lunchpauzes. De minimale groepsgrootte is niet verplicht, maar de maximale groepsgrootte is een strikte grens voor studenten.

Studenten registreren zich individueel en kunnen normaal gesproken maar één tijdslot per evenement reserveren. De openings- en sluitingstijd van de registratie en de annuleringsdeadline zijn onafhankelijk in te stellen. Studenten mogen hun tijdslot wijzigen zolang de registratie openstaat, ook na de annuleringsdeadline. Na deze deadline mogen zij niet meer annuleren.

Docenten en regisseurs kunnen inschrijvingen van deelnemers beheren en indien nodig handmatig de capaciteit van een tijdslot overschrijden. Dit vraagt om een expliciete bevestiging.

De applicatie beschermt persoonlijke informatie door dataminimalisatie, role-based access control (RBAC) en course-gebaseerde autorisatie. Studenten mogen geen toegang hebben tot de identiteit of registraties van andere studenten (NF-PS-01, NF-PS-02, NF-PS-08).

De tool waarborgt de data-integriteit wanneer meerdere gebruikers tegelijkertijd registreren. Registratiewijzigingen worden atomair verwerkt om inconsistente gegevens en onbedoelde overboeking van een tijdslot te voorkomen (NF-BDI-01).

De tool is uitbreidbaar en onderhoudbaar. De componenten hebben ieder een eigen, duidelijke verantwoordelijkheid, waardoor ze onafhankelijk te testen en te vervangen zijn (NF-MA-01, NF-MA-04).

# Functioneel ontwerp

Dit hoofdstuk beschrijft de hoofdfunctionaliteit van de Sign-Up Tool. Het ontwerp is gebaseerd op de requirements die zijn vastgesteld in het analyseverslag en de ontwerpprincipes uit het vorige hoofdstuk.

De focus ligt op de interactie tussen studenten, docenten/regisseurs, evenementen, tijdslots en registraties. Het ontwerp beschrijft ook de bedrijfsregels en uitzonderingen. De volgende hoofdstukken beschrijven de technische architectuur en het datamodel.

## Gebruikersrollen en autorisaties

De applicatie maakt onderscheid tussen twee functionele rollen: student en docent/regisseur. Docenten en regisseurs hebben dezelfde rechten binnen de tool. Regisseurs hebben een overkoepelende rol binnen de organisatie. Zoals weergegeven in @tbl:autorisatiematrix beschikken studenten en docenten/regisseurs over verschillende rechten binnen de Sign-Up Tool.

| Functionaliteit | Student | Medewerker |
|---|---|---|
| Relevante evenementen bekijken | Ja | Ja |
| Beschikbare tijdslots bekijken | Ja | Ja |
| Registreren voor een tijdslot | Eigen registratie | Handmatig registreren |
| Registraties wijzigen of annuleren | Eigen registratie | Registraties binnen de geautoriseerde context |
| Evenementen aanmaken en configureren | Nee | Ja |
| Deelnemersinformatie bekijken | Alleen eigen gegevens | Ja |
| Deelnemerslijsten genereren | Nee | Ja |
| Maximale capaciteit van een tijdslot overschrijden | Nee | Ja, na bevestiging |

: Autorisatiematrix voor studenten en medewerkers {#tbl:autorisatiematrix}

De gebruikersrol en coursecontext komen uit de Brightspace-integratie. De tool controleert de bevoegdheden voordat een gebruiker toegang krijgt tot functionaliteit en persoonsgegevens.

Binnen de POC is elk evenement gekoppeld aan één Brightspace-course. Alleen geautoriseerde gebruikers binnen die course mogen een evenement aanmaken.

## Usecases en gebruikersscenario's

Het functioneel ontwerp richt zich op de registratieworkflow: van het aanmaken van een evenement tot de studentregistratie en het verkrijgen van deelnemerslijsten.

### Aanmaken en beheren van evenementen

Geautoriseerde gebruikers kunnen een nieuw evenement aanmaken binnen hun Brightspace-courses.

Een evenement bevat informatie zoals een naam, beschrijving, coursecontext, locatie en docent. De docent/regisseur stelt ook een openingstijd voor de registratie, een sluitingstijd en een annuleringsdeadline in. Evenementen hebben één of meer beschikbaarheidsperiodes. Deze periodes geven de beschikbare tijd aan waarbinnen tijdslots en pauzes worden gepland.

De tool laat docenten/regisseurs een evenement aanmaken en instellen voordat het beschikbaar wordt voor studenten. Een evenement kan worden gepubliceerd zodra de configuratie compleet is. Een evenement zonder registraties kan worden verwijderd of bewerkt. Het vervangen van een bevestigde planning verloopt via de regeneratieprocedure, ongeacht of er registraties bestaan. Dit vereist een waarschuwing en expliciete bevestiging.

Deze functionaliteit is beschreven in de requirements FN-ETM-01, FN-ETM-02, FN-DRO-04 en FN-DRO-09.

### Tijdslotbeheer en capaciteitsmanagement

De planningsinterface laat docenten meerdere periodes vastleggen binnen een evenement. De generator verdeelt deze periodes in registratietijdslots van gelijke duur. Hiervoor zijn twee configuratiemodi beschikbaar:  
- Specifieke tijdsduur: de generator maximaliseert het aantal tijdslots.  
- Specifiek aantal tijdslots: de generator maximaliseert de uniforme duur per tijdslot.  

De tijdslotduur geldt voor het hele evenement en wordt bepaald in stappen van vijf minuten. De docent stelt een maximumaantal opeenvolgende tijdslots zonder pauze in, met een voorkeursduur en minimum- en maximumduur voor pauzes. De optionele lunchpauze kan per dag worden ingesteld, met een voorkeurstijd en toegestane verschuiving.

De resttijd wordt als buffer verdeeld en telt niet mee als pauze. De docent kiest voor geconcentreerde of verspreide buffers. De applicatie toont een visuele preview van de gegenereerde tijdslots, pauzes, buffers en begin- en eindtijden voordat het schema wordt vastgelegd.

Het minimale en maximale aantal studenten is configureerbaar. Het minimum is optioneel en blokkeert registraties niet. Het maximum is verplicht bij zelfregistratie door studenten.

Elk tijdslot heeft een zichtbare beschikbaarheidsstatus. Deze geeft aan of registratie mogelijk is en hoeveel plekken beschikbaar zijn. Na bevestiging van de planning kunnen medewerkers tijdslots zonder actieve registraties blokkeren of vrijgeven, zonder de tijden te veranderen. Handmatig tijdslots toevoegen, verwijderen of verplaatsen valt buiten de POC. Studenten hebben geen inzicht in de identiteit van andere deelnemers.

Deze functionaliteit is beschreven in de requirements FN-ETM-03, FN-ETM-04, FN-ETM-06 en FN-ETM-09.

### Studentregistratie, wijzigen en annuleren

Studenten openen de Sign-Up Tool vanuit de relevante Brightspace-course. De applicatie gebruikt de geauthenticeerde identiteit en coursecontext om relevante evenementen te tonen.

Een student selecteert een beschikbaar tijdslot en bevestigt de registratie. Binnen de POC kan een student maximaal één registratie per evenement hebben.

Voor registraties gelden drie onafhankelijke deadlines:  
- Registratieopening: het moment vanaf wanneer studenten zich kunnen registreren voor een evenement.  
- Registratiesluiting: het moment vanaf wanneer studenten zich niet langer kunnen registreren of hun registratie kunnen wijzigen.  
- Annuleringsdeadline: het laatste moment waarop studenten hun registratie kunnen annuleren zonder verplicht een ander tijdslot te kiezen.  

De annuleringsdeadline staat los van de registratiesluiting. Studenten kunnen hun registratie wijzigen zolang de registratie open is, zelfs als annuleren niet meer mogelijk is.

Het wijzigen van een registratie is één operatie. Mocht het gekozen tijdslot niet meer beschikbaar zijn, dan blijft de oorspronkelijke registratie ongewijzigd. Na een succesvolle registratie kunnen studenten de geselecteerde datum, tijd en locatie inzien. 

Deze functionaliteit is een uitwerking van de requirements FN-SR-01, FN-SR-02, FN-SR-04, FN-SR-05 en FN-SR-09.

### Deelnemeroverzichten en exports

Geautoriseerde docenten en regisseurs kunnen alle registraties van een evenement inzien.

Het deelnemersoverzicht toont de datum, tijd, geregistreerde deelnemers en resterende capaciteit. Deelnemers zijn gegroepeerd op datum en tijd, ter ondersteuning van de uitvoering van het assessment.

Het overzicht kan worden gebruikt om een deelnemerslijst te maken. Alleen informatie die nodig is voor de identificatie van deelnemers en de voorbereiding van de activiteit wordt toegevoegd.

Een export of afdrukbare versie kan als extra functie worden geleverd. Voor de informatie in de export gelden dezelfde regels als voor de applicatie zelf.

Deze functionaliteit is gebaseerd op FN-DRO-02, FN-DRO-05, FN-EXP-01, FN-EXP-03 en FN-EXP-04.

### Uitzonderingen en foutscenario's

De Sign-Up Tool moet met verschillende situaties om kunnen gaan wanneer de normale afhandeling van een registratie of het aanmaken van een evenement niet mogelijk is.

#### Volle tijdslots

Wanneer een tijdslot de geconfigureerde maximumcapaciteit bereikt, weigert de tool verdere registraties. De student krijgt een passend bericht en kan een ander tijdslot kiezen.

#### Gelijktijdige registratie

Wanneer meerdere studenten zich tegelijkertijd voor de laatste beschikbare plek in een tijdslot proberen te registreren, wordt maar één registratie geaccepteerd. De database blijft hierbij consistent.

#### Handmatige registratie en capaciteitsoverschrijding

Geautoriseerde docenten of regisseurs kunnen handmatig een registratie toevoegen of verplaatsen, ook na de normale deadlines. Hierbij mogen zij de maximumcapaciteit overschrijden na een expliciete waarschuwing en bevestiging. De applicatie registreert deze actie.

#### Aanpassen van de bestaande planning

Zodra een medewerker 'Planning opnieuw genereren' kiest, blokkeert de tool nieuwe registraties, wijzigingen en annuleringen voor het evenement. Tijdens het bekijken van de nieuwe planning blijven de bestaande tijdslots en registraties behouden.

De tool toont hoeveel registraties verloren gaan en vraagt om expliciete bevestiging. Daarna worden de bestaande planning en registraties binnen één atomaire databasetransactie vervangen. De actie wordt vastgelegd in de auditlog. Bij een fout blijven de oorspronkelijke gegevens behouden en kan de registratieblokkade gecontroleerd worden opgeheven. Bij annulering blijft de oorspronkelijke planning behouden en wordt de blokkade opgeheven.

#### Ongeldige coursecontext of ontoereikende rechten

De tool weigert aanvragen zodra de identiteit, coursecontext of autorisatie van de gebruiker niet kan worden geverifieerd. Studenten krijgen geen toegang tot deelnemersinformatie, behalve hun eigen gegevens.

## Acceptatiecriteria

Het functioneel ontwerp is gebaseerd op scenario's die zijn afgeleid uit de requirements.

Het functioneel ontwerp beschrijft hoe de requirements uit het analyseverslag zijn vertaald naar functionaliteit van de Sign-Up Tool. Op basis van deze requirements en de workflows in dit hoofdstuk zijn acceptatiecriteria opgesteld om te bepalen of de tool naar behoren werkt.

De acceptatiecriteria beschrijven zichtbaar en testbaar gedrag van de tool. Elk criterium is gekoppeld aan de relevante requirements. Hiermee kan de implementatie worden geëvalueerd aan de hand van de oorspronkelijke requirements.

De acceptatiecriteria (AC) staan in @tbl:functional-acceptance-criteria.

| Identificatie (ID) | Acceptatiecriterium | Requirements |
|---|---|---|
| AC-01 | Geautoriseerde medewerkers kunnen een evenement aanmaken met één of meerdere beschikbaarheidsperiodes. | FN-ETM-01, FN-ETM-02, FN-DRO-04 |
| AC-02 | Het systeem genereert tijdslots met een configureerbare duur en capaciteit. | FN-ETM-03, FN-ETM-04 |
| AC-03 | Studenten kunnen zich registreren voor een beschikbaar tijdslot zonder de maximale capaciteit te overschrijden. | FN-SR-01, NF-BDI-01 |
| AC-04 | Studenten kunnen niet meerdere actieve registraties voor hetzelfde evenement hebben. | FN-SR-09 |
| AC-05 | Studenten kunnen hun eigen registratie bekijken zonder toegang te hebben tot de identiteit van andere studenten. | FN-SR-05, NF-PS-02 |
| AC-06 | Studenten kunnen hun registratie wijzigen zolang de registratieperiode open is, onafhankelijk van de annuleringsdeadline. | FN-SR-04, FN-ETM-07, FN-ETM-08 |
| AC-07 | Geautoriseerde medewerkers kunnen deelnemerslijsten van hun evenementen bekijken. | FN-DRO-02, FN-DRO-05, FN-EXP-01 |
| AC-08 | Het bewust overschrijden van de maximale capaciteit vereist autorisatie als medewerker en een expliciete bevestiging. | NF-AUT-02, NF-BDI-01 |
| AC-09 | Gelijktijdige registraties mogen niet leiden tot onbedoelde overboekingen of inconsistente gegevens. | NF-BDI-01 |
| AC-10 | Gebruikers hebben alleen toegang tot evenementen en informatie waarvoor zij op basis van hun coursecontext en rol bevoegd zijn. | FN-CON-01, NF-AUT-02 |
| AC-11 | Studenten kunnen hun registratie na de annuleringsdeadline niet meer annuleren, ook wanneer het wijzigen van tijdslots nog wel is toegestaan. | FN-SR-02, FN-SR-04, FN-ETM-08 |
| AC-12 | Bij het starten van regeneratie worden registratiehandelingen tijdelijk geblokkeerd. De bestaande planning blijft tijdens de preview behouden. Vervanging vereist expliciete bevestiging, wordt atomair uitgevoerd en gelogd. Bij een fout blijven de oorspronkelijke gegevens behouden en is gecontroleerd herstel van de blokkade mogelijk. | FN-DRO-09, NF-BDI-01 |
| AC-13 | Medewerkers kunnen na bevestiging van de planning een tijdslot zonder actieve registraties blokkeren of vrijgeven, zonder andere tijdslots te wijzigen. | FN-ETM-09 |

: Acceptatiecriteria voor het functioneel ontwerp {#tbl:functional-acceptance-criteria}

Deze criteria vormen de initiële basis voor het testen van de POC. De focus ligt op de hoofdflow van het registratieproces, autorisatie en belangrijke uitzonderingen, maar ze dekken niet elke requirement.

In het realisatieverslag wordt beschreven hoe deze criteria zijn getest en of eraan is voldaan.