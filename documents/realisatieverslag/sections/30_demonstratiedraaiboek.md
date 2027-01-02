# Acceptatie- en demonstratiedraaiboek {#sec:acceptatie-en-demonstratiedraaiboek}

Met dit draaiboek kan de werking van de Sign-Up Tool (SUT) worden beoordeeld aan de hand van een aantal praktijkscenario's. De scenario's volgen de werkzaamheden van een medewerker en een student: van het aanmaken van een evenement tot het beheren van de planning en de registraties. Per scenario staan de relevante acceptatiecriteria vermeld. De koppeling met de requirements uit het analyseverslag staat aan het einde van deze bijlage.

## Voorbereiding

Volg voor het installeren en starten van de applicatie en het aanmaken van demonstratiegegevens de onderdelen Getting started en Local demonstration in de README van de SUT-repository. Gebruik de lokale demonstratieomgeving met fictieve gegevens.

Open de platformsimulator op <http://localhost:8001/lti/simulator/>. Selecteer hier de gebruiker en coursecontext. De simulator biedt twee mogelijkheden om de applicatie te openen: Launch in iframe en Open in new window.

De scenario's gebruiken Course A, Demo Instructor A, Demo Student A1 en Demo Student A2. Demo Instructor A heeft in Course B een studentenrol. Gebruik afzonderlijke browserprofielen wanneer meerdere gebruikers tegelijkertijd actief moeten zijn. Binnen één browserprofiel vervangt een nieuwe launch de eerdere gebruikers- en coursecontext. Gebruik per gebruiker één actuele bewerkingspagina en herlaad deze na wijzigingen vanuit een ander venster.

Maak voor de onderstaande scenario's eigen fictieve testevenementen aan. Er zijn twee evenementen nodig:

- Testevenement A: vaste tijdslotduur van 20 minuten en een capaciteit van twee studenten per tijdslot.
- Testevenement B: vast aantal tijdslots en een capaciteit van één student per tijdslot.

Stel de registratietermijnen zo in dat op het moment van testen geregistreerd, gewijzigd en geannuleerd kan worden. Bijvoorbeeld: registratie opent twee dagen geleden, annulering sluit morgen en registratie sluit overmorgen. Kies evenementdagen na de sluiting van de registratie. Pas de datums aan de dag van uitvoering aan.

## Scenario 1 – Toegang via de platformsimulator

Acceptatiecriterium: AC-10.

1. Selecteer in de simulator Course A en Demo Instructor A. Open de applicatie met *Launch in iframe*.
2. Controleer de weergegeven naam, course en rol. De medewerker heeft toegang tot het overzicht en de beheerfuncties voor evenementen.
3. Open de applicatie ook met Open in new window en controleer of dezelfde course en bevoegdheden getoond worden.
4. Selecteer Demo Student A1 in Course A. De applicatie toont de studenteninterface zonder beheerfuncties.
5. Selecteer Demo Instructor A in Course B. Controleer of deze gebruiker nu de studentenrol heeft en uitsluitend evenementen uit Course B kan zien.

De simulator voert een lokale LTI-login en een ondertekende LTI-launch uit. De directe demonstratielogin op <http://localhost:8000/demo/> kan worden gebruikt zonder LTI, maar toetst de LTI-integratie niet. De werkelijke koppeling met Brightspace van de Hanze is binnen deze omgeving niet te testen.

## Scenario 2 – Een evenement aanmaken en plannen

Acceptatiecriteria: AC-01, AC-02.

1. Open Course A als Demo Instructor A. Kies *Create event* en maak Testevenement A aan. Vul een titel, beschrijving, locatie en de drie registratietermijnen in.
2. Kies een vaste tijdslotduur van 20 minuten, een capaciteit van twee, maximaal drie opeenvolgende tijdslots en een minimale, gewenste en maximale pauzeduur van respectievelijk 5, 10 en 15 minuten. Kies een verspreide bufferverdeling.
3. Probeer een ongeldige tijdslotduur van 17 minuten op te slaan. De applicatie hoort de invoer te weigeren. Herstel de duur naar 20 minuten.
4. Voeg op de eerste evenementdag twee beschikbaarheidsperioden toe, bijvoorbeeld 09:00–11:00 en 13:00–15:00, en wijs aan iedere periode een docent toe. Voeg op de tweede dag een periode van 09:00–15:00 toe en stel een lunchpauze van 30 minuten in rond 12:00, met een verschuivingsruimte van 15 minuten.
5. Genereer een planningspreview. Controleer de duur en capaciteit van de tijdslots, de periodegrenzen, de lunchpauze, de reguliere pauzes en eventuele bufferwaarschuwingen. Tijdslots mogen elkaar niet overlappen. Pauzes, lunch en buffers zijn niet registreerbaar.
6. Bevestig de planning. Controleer of deze is opgeslagen. Open het evenement als student: zolang het evenement een concept is, mag het nog niet zichtbaar zijn. Publiceer vervolgens het evenement als medewerker en controleer opnieuw of het in het studentenoverzicht verschijnt.
7. Maak Testevenement B aan met de modus vast aantal tijdslots. Kies zes tijdslots, een capaciteit van één, dezelfde pauze-instellingen en bijvoorbeeld één periode van 09:00–12:00 zonder lunch. Genereer de preview, bevestig de planning en publiceer het evenement. Controleer of zes tijdslots met een uniforme berekende duur zijn gegenereerd.

## Scenario 3 – Registreren, wijzigen en blokkeren

Acceptatiecriteria: AC-03, AC-04, AC-05, AC-06, AC-11, AC-13.

1. Open Testevenement A als medewerker. Blokkeer één leeg tijdslot en controleer of alleen dit tijdslot van status verandert.
2. Open Testevenement A als Demo Student A1. Controleer of het geblokkeerde tijdslot niet geselecteerd kan worden. Registreer voor een beschikbaar tijdslot en controleer of de eigen registratie en de gewijzigde bezetting getoond worden.
3. Open hetzelfde evenement als Demo Student A2 en registreer voor hetzelfde tijdslot. Het tijdslot is nu vol. Controleer in de beide studentenweergaven de eigen registratie en de bezetting. De identiteit van de andere student mag niet zichtbaar zijn.
4. Ga terug naar Demo Student A1 en wijzig de registratie naar een ander vrij tijdslot. Controleer of de oorspronkelijke plaats vrijkomt, de nieuwe plaats bezet is en de student nog steeds maar één actieve registratie heeft.
5. Annuleer deze registratie vóór de annuleringsdeadline en registreer opnieuw. Controleer of de eigen registratiestatus telkens wordt bijgewerkt.
6. Open het evenement als medewerker. Probeer een tijdslot met een actieve registratie te blokkeren. Deze handeling moet worden geweigerd. Geef het eerder geblokkeerde lege tijdslot weer vrij.
7. Open Testevenement B als Demo Student A1 en registreer voor een vrij tijdslot. Open dit evenement vervolgens als Demo Student A2. Controleer of het bezette tijdslot met capaciteit één vol is en niet geselecteerd kan worden.

Controleer gedurende het scenario de vier registratiestatussen: Available, Partially available, Full en Unavailable. De medewerker heeft daarnaast inzicht in de eventuele beheerblokkade van een tijdslot.

## Scenario 4 – Deelnemers beheren en afdrukken

Acceptatiecriteria: AC-07, AC-08.

1. Open Testevenement A als medewerker en kies *Participants*. Controleer of de geregistreerde studenten en de bijbehorende tijdslots, bezetting en resterende capaciteit zichtbaar zijn.
2. Filter het overzicht op datum, tijdslot en toegewezen docent. Combineer de filters en herstel daarna het volledige overzicht.
3. Verplaats een bestaande registratie naar een vrij tijdslot. Annuleer een andere registratie en voeg de betreffende student opnieuw toe. Controleer na iedere wijziging het deelnemersoverzicht en de bezetting. Zorg dat voor scenario 7 minstens één actieve registratie aanwezig blijft in Testevenement A.
4. Open het deelnemersbeheer van Testevenement B. Voeg Demo Student A2 toe aan het in scenario 3 door Demo Student A1 bezette tijdslot. Controleer of de applicatie waarschuwt dat de capaciteit wordt overschreden en om expliciete bevestiging vraagt.
5. Ga eerst terug zonder de overschrijding te bevestigen. Controleer of de registratie niet is toegevoegd. Herhaal de handeling en bevestig de overschrijding. De tweede registratie mag nu worden toegevoegd en de overschrijding moet zichtbaar zijn.
6. Open de afdrukbare deelnemerslijst met een gekozen filter. Gebruik de afdrukfunctie van de browser. Controleer of de afdruk dezelfde gefilterde deelnemersgegevens bevat, zonder beheerknoppen of overbodige persoonlijke gegevens.

De medewerker kan uitsluitend bekende lokale coursegebruikers toevoegen. Het ophalen van onbekende courseleden via NRPS is niet beschikbaar in de POC.

## Scenario 5 – Registratietermijnen controleren

Acceptatiecriteria: AC-06, AC-11.

Gebruik Testevenement B, waarin inmiddels actieve registraties aanwezig zijn.

1. Zet als medewerker de registratieopening tijdelijk in de toekomst, vóór de annuleringsdeadline en registratiesluiting. Controleer als student of het niet mogelijk is om zich vóór de opening te registreren of een registratie te wijzigen. Herstel daarna de oorspronkelijke opening.
2. Pas als medewerker de annuleringsdeadline aan naar een tijdstip in het verleden, na de registratieopening. Laat de registratiesluiting in de toekomst staan.
3. Open het evenement als geregistreerde student. Controleer of annuleren niet meer is toegestaan, maar wijzigen naar een ander beschikbaar tijdslot nog wel.
4. Pas als medewerker de registratiesluiting aan naar een tijdstip in het verleden, na de annuleringsdeadline.
5. Open het evenement opnieuw als student. Controleer of de registratie nog zichtbaar is, maar zowel wijzigen als annuleren is geblokkeerd.
6. Herstel indien nodig de oorspronkelijke registratietermijnen.

Controleer bij het aanpassen van de termijnen als medewerker ook of de bestaande planning en registraties behouden blijven. De exacte tijdsgrenzen en rechtstreekse verzoeken buiten de geldige termijnen worden aanvullend door de geautomatiseerde tests getoetst.

## Scenario 6 – Rol- en coursegebonden toegang controleren

Acceptatiecriteria: AC-05, AC-07, AC-10.

1. Open Testevenement A als Demo Instructor A in Course A in een apart venster. Kopieer de URL van de medewerkersdetailpagina en het deelnemersoverzicht.
2. Selecteer vervolgens Demo Student A1 in Course A via de simulator. Controleer of de student uitsluitend de studenteninterface en de eigen registratie ziet. Open daarna de gekopieerde URL's. De student mag geen toegang krijgen tot de betreffende beheerpagina's of deelnemersgegevens.
3. Selecteer Demo Instructor A in Course B. Controleer of Testevenement A niet in het evenementenoverzicht verschijnt. Probeer de eerder gekopieerde URL's opnieuw te openen. De applicatie mag geen gegevens uit Course A tonen.
4. Selecteer opnieuw Demo Instructor A in Course A en controleer of de toegestane beheerfuncties weer beschikbaar zijn.

Dit scenario toetst de lokale rol- en coursecontext. De feitelijke toekenning en intrekking van rechten door Brightspace vereist een afzonderlijke integratietest binnen de Hanze.

## Scenario 7 – Een planning regenereren

Acceptatiecriterium: AC-12.

Gebruik Testevenement A met minimaal één actieve registratie. Bij bevestiging van regeneratie worden de bestaande registraties van dit evenement verwijderd.

1. Open het evenement als medewerker en start de regeneratie. Controleer of de registraties tijdelijk zijn geschorst en of de bestaande planning nog aanwezig is.
2. Wijzig één van de beschikbaarheidsperioden in de kandidaatplanning en genereer een preview. Controleer de nieuwe planning, het aantal registraties dat bij bevestiging wordt verwijderd en de waarschuwing voor de gevolgen.
3. Open hetzelfde evenement als student in een afzonderlijk browserprofiel. Controleer of tijdens de regeneratie geen registratiehandelingen mogelijk zijn.
4. Annuleer de regeneratie als medewerker. Controleer of de oorspronkelijke planning en registraties behouden zijn gebleven en de registratieschorsing is opgeheven.
5. Start de regeneratie opnieuw, wijzig de kandidaatplanning en genereer een preview. Bevestig de vervanging uitsluitend met de expliciete bevestiging in het formulier.
6. Controleer of de nieuwe planning is opgeslagen, de oorspronkelijke registraties zijn verwijderd en de registratieschorsing is opgeheven. Bij een nog open registratieperiode kunnen studenten zich opnieuw registreren.

De gebruikersinterface maakt het normale verloop en de annulering van regeneratie zichtbaar. Het terugdraaien van alle wijzigingen bij een databasefout en het gelijktijdig blokkeren van schrijfacties worden aanvullend met geautomatiseerde tests gecontroleerd.

## Scenario 8 – Een evenement wijzigen of verwijderen

Aanvullende toets: FN-DRO-09.

1. Open een testevenement met bestaande registraties als medewerker en wijzig de titel, locatie en registratietermijnen. Controleer of de wijzigingen zichtbaar zijn zonder dat de planning of registraties zijn vervangen.
2. Probeer dit evenement te verwijderen. De applicatie moet dit weigeren zolang er registratierecords bestaan. Annuleer de actieve registraties als medewerker en controleer of verwijderen ook met uitsluitend geannuleerde registraties wordt geweigerd.
3. Maak een afzonderlijk leeg concept aan en verwijder dit met expliciete bevestiging. Controleer of uitsluitend dit evenement uit het overzicht is verdwenen.

## Aanvullende technische verificatie

Niet alle technische acceptatiecriteria zijn door middel van de gebruikersinterface volledig toetsbaar. Voor deze controles kan de geautomatiseerde testsuite uit de repository worden gebruikt. De uitvoercommando's staan in het onderdeel *Verification* van de README.

| Controle | Wat wordt getoetst |
|---|---|
| Volledige testsuite | Bedrijfsregels, gegevensintegriteit, autorisatie, ongeldige invoer, tijdsgrenzen en regressies. |
| PostgreSQL-concurrencytests | Gelijktijdige registraties voor de laatste plaats, gelijktijdig beheer, eenmalige consumptie van een LTI-launch en rollback. Hiermee wordt met name AC-09 getoetst. |
| Integratie- en LTI-tests | Volledige medewerkers- en studentenworkflows, beide generatiemodi en ondertekende LTI-launches, waaronder afwijzing van ongeldige en herhaalde launches. |
| Regeneratietests | Behoud van de oorspronkelijke planning en registraties, auditregels en gecontroleerd herstel bij een geforceerde databasefout. |

De specifieke regeneratietests kunnen afzonderlijk worden uitgevoerd vanuit de repository:

```bash
docker compose exec -T web python manage.py test \
    events.tests.services.test_regeneration_confirmation \
    events.tests.views.test_regeneration_views \
    events.tests.concurrency.test_regeneration_concurrency \
    --noinput
```

Houd bij het uitvoeren van de gebruikersscenario's ook rekening met de basismaatregelen voor toegankelijkheid: navigeer met het toetsenbord, controleer zichtbare focusindicatoren en formulierlabels en probeer de applicatie bij een smalle vensterbreedte. De afdruk kan op A4 worden bekeken. Deze controles vormen geen volledige WCAG-toets.

## Relatie met de requirements

@tbl:toetsroutes-requirements laat zien met welke scenario's de functionele requirements uit het analyseverslag kunnen worden getoetst. De scenario's beschrijven de beschikbare functionaliteit; bij gedeeltelijk gerealiseerde requirements kan uitsluitend het lokale deel worden getoetst.

| Toetsroute | Relevante functionele requirements |
|---|---|
| Scenario 1 en 6 – Coursecontext en toegang | FN-CON-01, FN-SR-07 |
| Scenario 2 – Evenement aanmaken en plannen | FN-ETM-01, FN-ETM-02, FN-ETM-03, FN-ETM-04, FN-ETM-06, FN-ETM-07, FN-ETM-08, FN-DRO-03, FN-DRO-04, FN-DRO-10, FN-CON-02 |
| Scenario 3 en 5 – Registreren en termijnen | FN-ETM-07, FN-ETM-08, FN-ETM-09, FN-SR-01, FN-SR-02, FN-SR-04, FN-SR-05, FN-SR-09 |
| Scenario 4 – Deelnemersbeheer en afdrukken | FN-DRO-02, FN-DRO-05, FN-DRO-07, FN-EXP-01, FN-EXP-03, FN-EXP-04 |
| Scenario 7 en 8 – Regeneratie en evenementbeheer | FN-DRO-09, FN-DRO-10 |

: Toetsroutes voor functionele requirements {#tbl:toetsroutes-requirements}

De niet-functionele requirements worden aanvullend beoordeeld aan de hand van de gebruikersscenario's, geautomatiseerde tests, technische documentatie en de gerealiseerde architectuur. De toetsroutes staan in @tbl:toetsroutes-niet-functionele-requirements.

| Onderwerp | Requirements | Toetsroute |
|---|---|---|
| Privacy en minimale gegevensverwerking | NF-PS-01, NF-PS-02, NF-PS-03 | Scenario 3, 4 en 6; controle van de weergegeven en afgedrukte gegevens en de technische tests. |
| Beveiliging en toegangsbeperking | NF-PS-07, NF-PS-08, NF-AUT-02 | Scenario 1 en 6; autorisatie- en LTI-tests. |
| LTI, Brightspace en SSO | NF-INT-01, NF-INT-02, NF-AUT-01 | Scenario 1 en de integratie- en LTI-tests; uitsluitend lokaal gesimuleerd. |
| Gelijktijdig gebruik en audittrail | NF-BDI-01, NF-BDI-03 | Concurrency-, service- en regeneratietests; scenario 3, 4 en 7 als functionele illustratie. |
| Logging en monitoring | NF-BDI-02 | Applicatie- en containerlogs; daadwerkelijke operationele monitoring vereist verdere inrichting. |
| Onderhoudbaarheid en kwaliteitsborging | NF-MA-01, NF-MA-04, NF-MA-05, NF-MA-07 | README, broncode, gerealiseerde architectuur, geautomatiseerde tests en CI. |
| Gegevensstromen en technische documentatie | NF-PS-04, NF-MA-06 | Ontwerp- en realisatieverslag en README; verdere uitwerking bij overdracht en externe integratie. |
| Verwijdering van gegevens | NF-PS-09 | Scenario 7 en 8 en de bijbehorende tests; het uiteindelijke bewaarbeleid is nog vast te stellen. |

: Toetsroutes voor niet-functionele requirements {#tbl:toetsroutes-niet-functionele-requirements}

De volgende requirements zijn niet gerealiseerd, vallen buiten de scope van de POC of vereisen organisatorische besluitvorming. Ze kunnen daarom niet met de huidige gebruikersinterface worden getoetst. @tbl:toetsroutes-buiten-scope geeft hiervan een overzicht.

| Categorie | Requirements |
|---|---|
| Niet gerealiseerde functionaliteit | FN-ETM-11, FN-ETM-12, FN-CON-05 |
| Buiten de POC-scope (Won't) | FN-ETM-10, FN-SR-08, FN-DRO-08, FN-CON-04, NF-AUT-03 |
| Productie- en organisatievoorwaarden | NF-PS-05, NF-PS-06, NF-MA-02 |

: Requirements buiten de huidige functionele toetsing {#tbl:toetsroutes-buiten-scope}

De beoordeling van de requirements staat in het realisatieverslag en de bijbehorende requirementmatrix. De scenario's vormen een instructie voor het herhalen van de lokale functionele validatie, niet een verklaring dat alle scenario's formeel door eindgebruikers zijn geaccepteerd. Werkelijke Brightspace-integratie, gebruikersacceptatie, productiebelasting en organisatorische voorwaarden vereisen verdere validatie.
