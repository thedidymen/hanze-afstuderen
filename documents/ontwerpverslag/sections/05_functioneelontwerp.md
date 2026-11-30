Docenten en regisseurs mogen evenementen aanmaken en stellen de beschikbaarheidsperiodes vast voor één of meerdere dagen. Deze periodes worden opgedeeld in tijdslots met een configureerbare duur en capaciteit.

Het planningsproces ondersteunt pauzes en optionele lunchpauzes. De minimale groepsgrootte is niet verplicht, maar de maximale groepsgrootte is een strikte eis voor studenten.

Studenten registreren zich individueel en kunnen normaal gesproken maar één tijdslot per event reserveren. De openings- en sluitingstijd van de registratie en de annuleringsdeadline zijn onafhankelijk in te stellen. Studenten mogen hun tijdslot wijzigen zolang de registratie openstaat, ook na de annuleringsdeadline. Na de annuleringsdeadline kan er niet meer geannuleerd worden.

Docenten en regisseurs kunnen inschrijvingen van deelnemers beheren en indien nodig handmatig de capaciteit van een tijdslot overschrijden. Dit vraagt om een expliciete bevestiging.

De applicatie beschermt persoonlijke informatie door dataminimalisatie, role-based access control (RBAC) en course-gebaseerde autorisatie. Studenten mogen geen toegang hebben tot de identiteit of registraties van andere studenten (NF-PS-01, NF-PS-02, NF-PS-08).

De tool waarborgt de data-integriteit wanneer meerdere gebruikers tegelijkertijd registreren. Registratiewijzigingen worden atomair verwerkt om inconsistente data en onbedoelde overboeking van een tijdslot te voorkomen (NF-BDI-01).

De tool is uitbreidbaar en onderhoudbaar. De componenten hebben ieder een eigen en duidelijke verantwoordelijkheid, waardoor het mogelijk is om deze onafhankelijk te testen en te vervangen (NF-MA-01, NF-MA-04).

# Funtioneel ontwerp

Dit hoofdstuk beschrijft de hoofdfunctionaliteti van de Sign-Up Tool. Het ontwerp is gebaseerd op de requirements die zijn vast gesteld in het analyseverslag en de ontwerp principen uit het vorige hoofdstuk. 

De focus ligt op de interactie tussen studenten, docenten/regisseur, evenementen, tijdslots en registraties. Het ontwerp beschrijft ook de bedrijfregels en uitzonderingen. De volgende hoofstukken beschrijven de technische implementatie en het datamodel.

## Gebruikersrollen en autorisaties

De applicatie maakt onderscheid tussen twee functionele rollen: studenten en docent/regisseur. Docenten en regisseurs hebben dezelfde rechten binnen de tool. Regisseurs hebben een overkoepelende rol binnen de organisatie. Zoals weergegeven in @tbl:autorisatiematrix beschikken studenten en docenten/regisseurs over verschillende rechten binnen de Sign-Up Tool.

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

De gebruikers' rol en course context worden verkregen door de Brightspace integratie. De tool verifieerd de permissies voordat toegang wordt verkregen tot functionaliteit en persoonlijke informatie. 

Binnen de POC zal elk evenement gekoppeld zijn aan een enkele course binnen Brightspace. Toegang tot het opzetten van een evenement is voorbehouden aan geautoriseerde gebruikers binnen de Brigthspace-course. 

## Usecases en gebruikersscenario's

Het functioneel ontwerp focust zich op de registratie workflow, van het opzetten van een evenement tot de student registratie en het verkrijgen van de deelnemerlijsten. 

### Aanmaken en beheren van evenementen

Geautoriseerde gebruikers kunnen een nieuwe evenement aanmaken binnen de hun Brightspace-courses. 

Een evenement bevat informatie zoals een naam, beschrijving, course context, locatie en docent. De docent/regisseur stelt ook een openingstijd voor de registratie, een sluitingstijd en een annulerings deadline. Evenementen hebben een of meer beschikbaarheids periodes. Deze periodes geven de tijdsvlakken waarvoor een student zich kan registreren voor de activiteit. 

De tool laat docenten/regisseurs een evenement aanmaken en instellen voordat deze beschikbaar wordt voor de studenten. Een evenement kan gepubliceerd worden zodra de configuratie compleet is. Een evenement zonder registraties kan verwijdert of bewerkt worden. Zodra registraties bestaan, kunnen wijzigingen of verwijdering ongewenste effecten hebben (TO DO: is dat erg?).

De beschreven functionaliteit ligt in deze requirement: FN-ETM-01, FN-ETM-02, FN-DRO-04 and FN-DRO-09.

### Tijdslotbeheer en capaciteitsmanagement

De plannings interface laat docenten meerdere periodes vastleggen in een evenment. Deze periodes worden verdeelt in registratie slots van een gelijke duur. Hiervoor zijn er 2 configuratie modes beschikbaar in het ontwerp:
- Specifieke tijdsduur en het aantal slots wordt berekend.
- Specifiek aantal slots en de tijd per slot wordt berekend. 

Tijdslotsduur zijn afgerond tot vijf minuten stappen. Regulier pauzes worden geconfigureerd na een specifiek aantal tijdslots of na een verlopen periode. De optionele lunch pauze kan voor elke dag apart worden geconfigureerd. 

De resttijd wordt verdeelt over de pauzes als extra buffer. De applicatie geeft een visuele preview van de gegenereerde tijdslots, pauzes, rest tijd, start en end tijd voordat het schema wordt vast gelegd. 

Minimum en maximum aantal studenten is configureerbaar. Het minimum is optioneel en blokkeert niet de registraties. Het maximum is niet optioneel voor de studenten zelf-registratie. 

Elk tijdslot heeft een zichtbaar beschikbaarheid status. Deze geeft aan of registratie mogelijk is en hoeveel plekken beschikbaar zijn. Studenten hebben geen inzicht in de indentiteit van de andere deelnemers.

Deze functionaliteit wordt benoemt in deze requirements: FN-ETM-03, FN-ETM-04, FN-ETM-06 and FN-ETM-09.

### Studentregistratie, wijzigen en annuleren

Studenten openen de Sign-Up Tool vanuit de relevante Brightspace course. De applicatie gebruikt de geauthenticeerde indentiteit en course context om de relevante evenementen te tonen. 

Een student selecteert een beschikbaar tijdslot en bevestigd de registratie. Bij default kan een student een registratie per evenement hebben. 

Registratie bevaten een aantal onafhankelijke deadlines:
- Registatie opening: Vanaf welk moment kunnen studenten zich registreren voor een evenement. 
- Registratie sluiting: Vanaf welk moment kunnen studenten niet langer registreren of hun registratie wijzigen.
- Annulerings deadline: Tot welk moment studeten hun registratie kunnen annuleren, zonder verplicht een andere tijdslot te kiezen. 

De annulerings deadline is onafhankelijk van de registratie sluitingstijd. Studenten kunnen de registratie wijzigen zolang de registratie open is, zelf als annuleren niet meer mogelijk is. 

Het wijzigen van een registratie is een enkele operatie. Mocht het geselecteerd tijdslot niet meer beschikbaar zijn, blijft de orsprondelijke registratie onveranderd. 

Na een succesvolle registratie kunnen studenten de geselecteerde datum, tijd en locatie inzien. 

Deze functionaliteit is een uitwerking van deze requirements: FN-SR-01, FN-SR-02, FN-SR-04, FN-SR-05 and FN-SR-09.

### Deelnemeroverzichten en exports

Geauthoriseerde docenten en regisseurs kunnen alle registraties van een evenement inzien. 

Het deelnemer overzicht laat de datum, tijd en registreerde deelnemers en overgebleven capaciteit zien. Deelnemers zijn gegroept op datum en tijd ter ondersteuning van de uitvoering van het assesment. 

Het overzicht kan gebruikt worden om tot een deelnemerlijst komen. Alleen informatie nodig voor de indentificatie van deelnemers en voorbereiding voor de activiteit wordt toegevoegd. 

Een export of printbare versie kan gelevert worden als extra functie. De informatie in de export is gebonden aan dezelfde regels als de applicatie zelf. 

De functionaliteit is gebaseert op FN-DRO-02, FN-DRO-05, FN-EXP-01, FN-EXP-03 and FN-EXP-04.

### Uitzonderingen en foutscenario's

De Sign-Up tool moet met verschillende situaties om kunnen gaan, als normale afhandeling van de regstratie of aanmaken van evenement niet meer mogelijk is. 

**Volle tijdslots**

Wanneer een tijdslot het geconfigureerde maximum bereikt, worden verdere registraties geweigerd. De tool geeft een passend bericht aan de student en laat de student een ander tijdslot kiezen. 

**Gelijktijdige registratie**

Zodra meerdere studenten het laatste tijdslot tegelijkertijd proberen te registreren, wordt maar een registratie geaccepteerd. Hierbij blijft de database consistent. 

**Handmatige registratie en beschikbaarheid overschreiding**

Geauthoriseerde docenten of regisseur kunnen handmatig een registratie toevoegen of verplaatsen, ook na de normale deadlines. Hierbij mag het maximum worden overschreden, na een explicite waarschuwing. Deze actie wordt geregistreerd. 

**Aanpassen beschikbare planning**

Voor de regeneratie van een evenement bestaan verschillende scenarios:
- Geen registraties aanwezig: de planning mag direct worden aangepast.
- Registraties aanwezig: de docent/regisseur krijgt een duidelijke waarschuwing dat bestaande tijdslots en registraties verloren gaan.

Na bevestiging, worden de bestaande planning en registratie verwijderd. Bij een fout blijven, indien mogelijk, de oorspronkelijke planning en registraties behouden. Dit is één databasetransactie en de administratieve handeling wordt vastgelegd in de auditlog 

**Invalide course context of on toereikende rechten**

De Tool weigert requests zodra de gebruikers' indentiteit, course context of authorisatie niet geverifieerd kan worden. Studenten krijgen geen toegang tot deelnemers informatie anders dan hun eigen. 

## Acceptatiecriteria

Het functioneel ontwerp is ontstaan uit scenarios afgeleid uit de requirements.

Het functioneel ontwerp beschrijft hoe de requirements vanuit het analyse rapport zijn vertaald naar functionaliteit van de Sign-Up Tool. Op basis van de requirements en de workflows beschreven in dit hoofdstuk zijn acceptatie criteria op gesteld om te bepalen of de tool naar behoren werkt. 

De acceptatie criteria beschrijven zichtbaar en testbaar gedrag van de tool. Elk criteria is gelinkt aan de relevante requirements. Hiermee kan de implentatie worden geevalueerd tegen de orginele requirements. 

Hieronder staan de acceptatie criteria in een tabel @tbl:functional-acceptance-criteria.

| ID | Acceptatiecriterium | Requirements |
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
| AC-12 | Het opnieuw genereren van een planning met bestaande registraties vereist expliciete bevestiging. De handeling vervangt de planning en bijbehorende registraties volledig, of laat bij een mislukking de oorspronkelijke gegevens ongewijzigd. | FN-DRO-09, NF-BDI-01 |

: Acceptatiecriteria voor het functioneel ontwerp {#tbl:functional-acceptance-criteria}

Deze criteria geven de intiele basis voor het testen van de POC. De focus ligt hier op de hoofdflow van het registratie proces, authorisatie en belangrijke uitzonderingen, maar dekken niet elke requirement. 

Binnen het realisatie rapport wordt beschreven hoe deze criteria zijn getest en of er aan voldaan is. 