# Gebruikersinterface

Dit hoofdstuk beschrijft de gebruikersinterface voor de Sign-Up Tool. Het vertaalt de workflows van het functioneel ontwerp naar een aantal pagina's voor studenten en docenten. De beschrijvingen vormen de basis voor de eerste ontwerpen van de POC.

De gebruiker opent de interface vanuit de Brightspace-course. De applicatie gebruikt met Django gerenderde pagina's, Brightspace UI Web Components en JavaScript voor de interactieve planningspreview [@brightspaceUiCore]. Tijdens de realisatie testen we het definitieve uiterlijk en gedrag binnen de Hanze-omgeving.

## Gebruikersinteractie en navigatie

Gebruikers openen de applicatie via een course-specifieke Learning Tools Interoperability (LTI)-link in Brightspace. Nadat de applicatie de start heeft gevalideerd, gebruikt zij de identiteit, rol en coursecontext van de gebruiker om vast te stellen welke informatie en functies zichtbaar zijn. @fig:gebruikersinterface_navigatie toont de voorgestelde flow.

Binnen de applicatie zijn er twee functionele weergaven:

- Student: overzicht van relevante evenementen, details en tijdslots, eigen registratie en toegestane wijzigingen of annuleringen.
- Medewerker: evenementenoverzicht, aanmaken en plannen van evenementen, deelnemersbeheer en deelnemerslijsten. Docenten en regisseurs hebben dezelfde applicatierechten, maar evenementenbeheer en deelnemersbeheer hebben ieder een eigen plek in de interface.

De navigatie vervangt niet de server-side autorisatie. Als de applicatie de LTI-context niet kan valideren of een gebruiker onvoldoende rechten heeft, toont zij een melding zonder course- of deelnemersgegevens te laten zien (NF-AUT-01, NF-AUT-02, NF-PS-08).

![Voorgestelde navigatiestructuur voor studenten en medewerkers](assets/generated/gebruikersinterface_navigatie.png){#fig:gebruikersinterface_navigatie width=90%}

## Schermontwerpen

De schermindelingen hieronder beschrijven de informatiehiërarchie en acties. Ze zijn eenvoudig gehouden voor de eerste POC, zodat we ze makkelijk kunnen bouwen. Na evaluatie kunnen we verder kijken naar de styling en interactiedetails.

### Studenten

**Course-evenementenoverzicht:**

De landingspagina toont alleen relevante evenementen van de course. Elk evenement toont een titel, datum of datumbereik, korte beschrijving en registratiestatus. Een student moet een bestaande registratie makkelijk kunnen herkennen (FN-SR-05, FN-SR-07).

**Evenementdetails en registratie:**

Wanneer een student een evenement selecteert, toont de interface de details van dat evenement. Als er al een registratie bestaat, toont de interface de registratiegegevens en de toegestane wijzigings- en annuleringsacties. Wanneer de student de registratie wil wijzigen, worden de beschikbare tijdslots opnieuw zichtbaar. Als er nog geen registratie bestaat, toont de interface de beschikbare tijdslots en bijbehorende acties. De identiteit van andere geregistreerde studenten is nooit zichtbaar (NF-PS-02).

Een student selecteert een tijdslot en bevestigt de registratie. Als de annuleringsdeadline al is verstreken, meldt de interface vóór de bevestiging expliciet dat annuleren niet meer mogelijk is. Een student met een bestaande registratie kan een ander tijdslot kiezen zolang de registratie openstaat. Na de annuleringsdeadline verdwijnt de annuleringsactie, maar de student kan tot de sluiting van de registratie nog wel van tijdslot wisselen (FN-SR-01, FN-SR-02, FN-SR-04).

@lst:studentview geeft een vereenvoudigde schermstructuur voor studenten.

```{#lst:studentview .text caption="Schematische weergave van de studenteninterface"}
+-------------------------------------------------------------------+
| Sign-Up Tool                              Course: [course]        |
+-------------------------------------------------------------------+
| Evenement: [titel]                                                |
| Datum(s) / locatie / beschrijving                                 |
| Registreren mogelijk tot: [datum en tijd]                         |
| Annuleren mogelijk tot: [datum en tijd]                           |
+-------------------------------------------------------------------+
| Mijn registratie                                                  |
| [Huidig tijdslot of: Geen registratie]                            |
| [Wijzigen] [Annuleren]                                            |
+-------------------------------------------------------------------+
| Beschikbare tijdslots                                             |
| [Datum] [Begin - eind] [Beschikbaar / Vol] [Selecteren]           |
| [Datum] [Begin - eind] [Beschikbaar / Vol] [Selecteren]           |
+-------------------------------------------------------------------+
| [Bevestiging of foutmelding]                                      |
+-------------------------------------------------------------------+
```

Bij de bevestiging controleert de backend het geselecteerde tijdslot opnieuw. Als de capaciteit ondertussen is bereikt, meldt de interface dat het tijdslot niet langer beschikbaar is. Bij een mislukte wijziging blijft de oorspronkelijke registratie behouden (NF-BDI-01).

### Regisseurs en docenten

Evenementenbeheer:

Medewerkers zien de evenementen die bij de course horen. Ze kunnen een evenement openen, aanmaken en de basisinformatie beheren. De evenementdetails bevatten de titel, beschrijving, locatie, docenten, registratieopening, registratiesluiting en annuleringsdeadline.

Beschikbaarheids- en planningseditor:

Het plannen van een evenement bestaat uit twee delen. Eerst kunnen medewerkers beschikbaarheidsperiodes voor verschillende dagen toevoegen. Per dag kunnen ze een optionele lunchpauze configureren. Daarna kiezen ze een vaste tijdslotduur of een gewenst aantal tijdslots. Ook stellen ze de minimale en maximale groepsgrootte en de pauzes in. De preview toont de begin- en eindtijden van tijdslots, pauzes, lunch en buffertijd. Binnen een evenement hebben alle tijdslots dezelfde duur. De planningsservice valideert de afrondings- en verdelingsregels (FN-ETM-03, FN-ETM-04, FN-ETM-06).

@lst:eventeditor geeft een vereenvoudigde schermstructuur voor het configureren en genereren van een evenement.

```{#lst:eventeditor .text caption="Schematische weergave van de evenementconfiguratie"}
+--------------------------------------------------------------------------------+
| Evenementbeheer                                                                |
| [Algemene informatie] [Beschikbaarheid] [Planning] [Deelnemers]                |
+--------------------------------------------------------------------------------+
| Stap 1: Beschikbaarheidsperiodes                                               |
| [Dag 1] 09:00 - 16:00    [+ Periode toevoegen]                                 |
| [Dag 2] 09:00 - 12:00    [+ Periode toevoegen]                                 |
| Lunch per dag: [Begintijd] [Duur] [Toegestane verschuiving]                    |
+--------------------------------------------------------------------------------+
| Stap 2: Planningsinstellingen                                                  |
| [Vaste tijdslotduur OF vast aantal tijdslots]                                  |
| [Minimale groepsgrootte] [Maximale capaciteit]                                 |
| [Maximaal aantal opeenvolgende tijdslots]                                      |
| Pauzeduur: [Minimum] [Voorkeur] [Maximum]                                      |
| Bufferverdeling: [Geconcentreerd / Verspreid]                                  |
| [Planningsvoorstel genereren]                                                  |
+--------------------------------------------------------------------------------+
| Planningsvoorstel                                                              |
| 09:00 [Tijdslot] [Tijdslot] [Pauze] [Tijdslot] ... [Lunch] ...                 |
| [Begin- en eindtijden per blok, legenda en waarschuwingen]                     |
+--------------------------------------------------------------------------------+
| [Instellingen aanpassen]                         [Planning bevestigen]         |
+--------------------------------------------------------------------------------+
```

Medewerkers kunnen de instellingen aanpassen en een nieuw voorstel genereren voordat ze de planning bevestigen. Na bevestiging kunnen ze individuele tijdslots blokkeren of weer vrijgeven zonder de rest van de planning te wijzigen. Als er al registraties bestaan, kunnen medewerkers de planning alleen via de afgesproken regeneratieprocedure vervangen. De applicatie blokkeert dan tijdelijk de registratiehandelingen en vraagt expliciete bevestiging voordat zij de bestaande planning en registraties vervangt (FN-DRO-09).

Deelnemersbeheer:

Medewerkers kunnen het deelnemersoverzicht van een evenement openen, gegroepeerd op datum en tijdslot. Elk tijdslot toont de geregistreerde deelnemers en de bezetting ten opzichte van de capaciteit. Bij minder aanmeldingen dan het ingestelde minimum toont de interface een melding, maar de registraties blijven geldig.

Medewerkers kunnen handmatig een student registreren. Of ze ook studenten kunnen toevoegen die de tool nog niet hebben geopend, hangt af van de beschikbaarheid van Names and Roles Provisioning Services (NRPS).

Een handmatige actie van een medewerker kan de capaciteit overschrijden. De interface toont dan een waarschuwing en vraagt om bevestiging voordat de backend deze uitzondering toestaat. De deelnemerslijst bevat alleen informatie die nodig is voor het doel (FN-DRO-02, FN-DRO-07, FN-EXP-01, FN-EXP-04).

@lst:participants geeft een vereenvoudigde schermstructuur voor het deelnemersbeheer.

```{#lst:participants .text caption="Schematische weergave van het deelnemersbeheer"}
+------------------------------------------------------------------------+
| Deelnemers: [Evenementtitel]                                           |
| [Datumfilter] [Tijdslotfilter] [Afdrukken / Exporteren]                |
+------------------------------------------------------------------------+
| Tijdslot          Bezetting        Deelnemers                          |
| 09:00 - 09:20     4 / 5            [Namen studenten]                   |
| 09:20 - 09:40     6 / 5            [Namen studenten]                   |
|                                    Capaciteit overschreden             |
+------------------------------------------------------------------------+
| [Student toevoegen] [Registratie verplaatsen] [Registratie annuleren]  |
| [Waarschuwing en bevestiging bij capaciteitsoverschrijding]            |
+------------------------------------------------------------------------+
```

## Onderbouwing van UI-keuzes

De interface volgt de registratieworkflow in plaats van de structuur van de bestaande Brightspace Group-tool over te nemen. We kiezen voor een klein aantal schermen, zodat studenten makkelijk en snel een evenement kunnen vinden en een tijdslot kunnen kiezen.

De interface scheidt de weergaven voor studenten en medewerkers om te voorkomen dat persoonlijke gegevens bij onbevoegde gebruikers terechtkomen. Alleen geautoriseerde medewerkers zien de namen van deelnemers. De backend controleert de rechten bij ieder verzoek (NF-PS-02, NF-PS-08).

De interface presenteert evenementenbeheer en deelnemersbeheer apart, omdat het verschillende activiteiten zijn. De planningseditor met twee stappen maakt onderscheid tussen de beschikbare tijd en het genereren van tijdslots. Een visuele weergave maakt conflicten, (lunch)pauzes en buffertijd zichtbaar voordat de medewerker de planning bevestigt.

De interface gebruikt herkenbare labels, zichtbare statusinformatie, bevestigingen bij ingrijpende acties en duidelijke foutmeldingen. Gebruikers moeten de acties ook met het toetsenbord kunnen uitvoeren. De interface combineert kleur met tekst, bijvoorbeeld de labels 'Beschikbaar', 'Vol' en 'Geblokkeerd', zodat de status niet alleen van kleur afhangt. Geselecteerde Brightspace UI-componenten ondersteunen een consistente weergave, maar nemen niet automatisch de styling van de omliggende pagina over wanneer de tool in een iframe staat [@brightspaceUiCore].

Deze keuzes vormen het startpunt voor de implementatie. We moeten de vormgeving nog evalueren. Tijdens de realisatie documenteren we het uiteindelijke product en eventuele afwijkingen van dit ontwerp.
