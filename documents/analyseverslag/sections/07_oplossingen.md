# Oplossingen {#sec:oplossingen}

## Inleiding

Voor de Sign-Up Tool zijn verschillende oplossingsrichtingen onderzocht. De alternatieven variëren van bestaande Brightspace-functionaliteit tot commerciële planningstools en een maatwerkoplossing.

De requirements uit @sec:requirements vormen de basis voor de initiële selectie. Hierbij ligt de nadruk op de Must-requirements, zoals tijdslots, capaciteit, privacy, deelnemersoverzichten, Brightspace-integratie en SSO.

### Brightspace Groups

In de huidige situatie gebruikt Verpleegkunde de zelfinschrijvingsgroepen van Brightspace als tijdslots. @sec:huidige-situatie beschrijft deze werkwijze uitgebreid.

Deze functionaliteit is voornamelijk bedoeld om studenten in groepen in te delen en niet specifiek voor assessmentregistratie. De huidige werkwijze vormt het uitgangspunt voor de beoordeling van nieuwe oplossingen.

## Overwogen oplossingen

Mogelijke oplossingen zijn gevonden door verkennend te zoeken met Google en ChatGPT. De zoektermen waren gericht op combinaties van planningstools, zelfregistratie, assessmentplanning, Brightspace, D2L en LTI-integratie. Het doel was om een brede verzameling mogelijke oplossingen te identificeren.

### Algemene planningstools

Verschillende algemene planningstools zijn overwogen, waaronder Calendly, SimplyBook.me en Cal.com. Deze producten ondersteunen basisfunctionaliteit voor het configureren van afspraken, beschikbaarheid en zelfregistratie.

Calendly [@calendly] is een commercieel planningsplatform dat individuele en groepsafspraken integreert met agenda's en identiteitsplatforms. Het platform richt zich voornamelijk op afspraken tussen organisatoren en genodigden, en niet op onderwijsactiviteiten binnen een LMS-course. Voor de onderzochte werkwijze is geen geschikte Brightspace-integratie gevonden waarmee de gebruikers- en coursecontext kan worden hergebruikt (NF-INT-02, FN-CON-01, NF-AUT-02).

SimplyBook.me [@simplybook] biedt een boekingssysteem met onder andere groepsboekingen, configureerbare capaciteit, wachtlijsten en administratieve functionaliteit. Functioneel sluit dit dichter aan op het gewenste registratieproces dan een eenvoudige afsprakenplanner. Het product richt zich echter voornamelijk op zelfstandige boekingsprocessen. Een geschikte Brightspace-integratie is niet gevonden (NF-INT-02, NF-AUT-01, FN-CON-01).

Cal.com [@cal.com] is een opensourceplanningstool die zelf gehost kan worden. Dit biedt meer technische controle, onder andere op het gebied van data-eigenaarschap en uitbreidbaarheid. Het product ondersteunt individuele en teamplanningen. Een geschikte LMS-integratie zou aanvullend ontwikkeld moeten worden, waardoor deze oplossingsrichting kenmerken van maatwerk krijgt (NF-INT-02, NF-AUT-02, FN-CON-01).

Deze producten laten zien dat er voldoende algemene planningssoftware beschikbaar is. De belangrijkste beperking zit niet in het aanbieden van tijdslots, maar in de aansluiting op de onderwijscontext en de integratie met Brightspace.

Daarom zijn de algemene planningstools niet geselecteerd voor de shortlist. Microsoft Bookings is hierop een uitzondering vanwege de relatie met de bestaande Microsoft 365-omgeving van de Hanze.

### TimeEdit

TimeEdit [@timeedit] biedt functionaliteit voor academische planning, studentenplanning en registratie. Functionaliteit zoals zelfregistratie, configureerbare groepscapaciteit en registratieperiodes sluit aan op de behoeften van de Sign-Up Tool.

TimeEdit richt zich voornamelijk op modules, geplande activiteiten en studentengroepen. Uit de beschikbare documentatie blijkt onvoldoende of medewerkers zelfstandig evenementen met meerdere registratiemomenten kunnen opzetten (FN-ETM-01, FN-ETM-03, FN-DRO-04). De beschreven Brightspace-integratie lijkt voornamelijk gericht op de synchronisatie van courses en planningen. Ondersteuning van de gewenste gebruikers- en coursecontext via LTI 1.3 is niet geverifieerd (NF-INT-02, FN-CON-01).

Een praktische evaluatie was niet mogelijk door het ontbreken van toegang tot een testomgeving of een demonstratie van de beoogde workflow.

TimeEdit blijft een relevant product vanwege het bestaande gebruik binnen de Hanze [@TimeEditAcademy; @JaarverslagHanze23].

### Xedule

Xedule biedt ondersteuning voor onderwijsplanning en examenlogistiek. Via My Xedule kunnen studenten zich inschrijven voor geplande lessen en tentamens. Daarnaast ondersteunt het platform groepskeuze, configureerbare inschrijfperioden en deelnemersbeheer [@xdMyXOverview; @xdExamEnrollment; @xdGroupChoice].

Zowel de tentameninschrijvingen als de groepskeuze zijn onderzocht als mogelijke alternatieven voor de Sign-Up Tool. Hoewel beide workflows zelfregistratie ondersteunen, blijkt uit de beschikbare documentatie niet of docenten en regisseurs zelfstandig een assessment met meerdere inschrijfbare tijdslots kunnen opzetten en daarbij de vereiste registratieregels kunnen handhaven (FN-ETM-01, FN-ETM-03, FN-SR-09 en FN-DRO-04).

Saxion beschrijft een integratie tussen Xedule en Brightspace voor het synchroniseren van course- en sectie-inschrijvingen. Deze integratie toont echter niet aan dat een registratie-evenement vanuit de coursecontext van Brightspace toegankelijk kan worden gemaakt (NF-INT-01 en NF-INT-02) [@xdSaxionIntegration].

Daarnaast is My Xedule afhankelijk van Xedule als onderliggend planningssysteem [@xdSurfDpia, § 3.1.2]. Aangezien de Hanze al gebruikmaakt van TimeEdit, kan de introductie van Xedule leiden tot overlappende functionaliteit, aanvullende integraties en extra beheerwerkzaamheden.

Ondanks de relevante inschrijffunctionaliteit is er onvoldoende bewijs gevonden om Xedule op te nemen in de shortlist.

### Zoom LTI Pro / Easy Scheduler

Zoom LTI Pro [@zoom] is een relevant alternatief, omdat Easy Scheduler binnen een LMS werkt. Docenten kunnen beschikbare tijdslots publiceren en studenten kunnen afspraken selecteren en annuleren vanuit de LTI-interface. De oplossing maakt gebruik van LTI 1.3, dat ook door Brightspace wordt ondersteund.

Easy Scheduler richt zich voornamelijk op individuele afspraken in plaats van assessments waarbij meerdere studenten hetzelfde tijdslot kunnen boeken (FN-ETM-04). Ook is onvoldoende duidelijk of de oplossing het gewenste deelnemersoverzicht ondersteunt (FN-DRO-05).

### Microsoft Bookings

Microsoft Bookings [@bookings] maakt onderdeel uit van de Microsoft 365-omgeving die de Hanze al gebruikt. Hierdoor is de oplossing interessant vanuit het perspectief van de bestaande ICT-omgeving.

De functionaliteit van Bookings sluit gedeeltelijk aan op de beoogde workflow. Het product ondersteunt configureerbare diensten, beschikbaarheid en groepsafspraken met een maximumaantal deelnemers. Medewerkers beheren afspraken en deelnemersinformatie. Daarnaast integreert Bookings met Outlook en Teams.

Enkele belangrijke requirements worden in de onderzochte werkwijze echter niet ondersteund. Microsoft biedt een LTI 1.3-integratie tussen Microsoft 365 en Brightspace, maar Bookings maakt geen onderdeel uit van deze integratie. Hierdoor kunnen de Brightspace-coursecontext en gebruikersrollen niet zonder aanvullende maatregelen worden hergebruikt (NF-INT-02, FN-CON-01, NF-AUT-02).

Ook is niet geverifieerd of Bookings de resterende capaciteit kan tonen (FN-ETM-09) en studenten kan beperken tot één actieve registratie per evenement (FN-SR-09).

Ondanks de aansluiting op de bestaande Microsoft-omgeving is Bookings daarom niet geselecteerd voor verdere evaluatie.

### ConexED

ConexED [@connexed] is een platform voor het hoger onderwijs. Het ondersteunt het aanmaken van afspraken en evenementen, capaciteitsbeheer, rapportages en verschillende gebruikersrollen. De documentatie noemt ondersteuning voor Brightspace en SSO.

De beschikbare documentatie geeft echter onvoldoende inzicht in de werking van de Brightspace-integratie via LTI 1.3 (NF-INT-02, FN-CON-01, NF-AUT-02). Ook is onvoldoende duidelijk of de oplossing de beoogde assessmentworkflow kan ondersteunen (FN-ETM-01, FN-ETM-03, FN-DRO-04).

Daarnaast vragen de hostinglocatie en verwerking van persoonsgegevens om nadere verificatie.

Vanwege deze onzekerheden is ConexED niet opgenomen in de shortlist.

## Shortlist

Het initiële onderzoek is gebruikt om het aantal mogelijke oplossingen terug te brengen tot een shortlist. De selectiecriteria zijn dat er geen aantoonbaar conflict bestaat met een Must-requirement en dat er voldoende aanleiding is om te verwachten dat de oplossing de beoogde workflow kan ondersteunen.

Selectie voor de shortlist betekent niet dat de oplossing aantoonbaar aan alle requirements voldoet. Hiervoor is verdere beoordeling nodig.

Om de initiële vergelijking leesbaar te houden, zijn de Must-requirements gegroepeerd:

- Tijdslots - Het aanmaken en configureren van evenementen, metadata, tijdslots, capaciteit en tijdslotstatus, en het zelfstandig opzetten van een evenement (FN-ETM-01, FN-ETM-02, FN-ETM-03, FN-ETM-04, FN-ETM-09, FN-DRO-04).
- Registratie - De zelfregistratie voor een evenement, het bekijken van de eigen registratie en het voorkomen van dubbele registraties (FN-SR-01, FN-SR-05, FN-SR-09).
- Docenten - Deelnemers- en tijdslotoverzichten en het genereren van deelnemerslijsten (FN-DRO-02, FN-DRO-05, FN-EXP-01).
- Context - Het koppelen van evenementen aan de onderwijscontext, RBAC, Brightspace-integratie en SSO (FN-CON-01, NF-INT-01, NF-INT-02, NF-AUT-01, NF-AUT-02).
- Privacy en security - Dataminimalisatie, inzicht in de eigen registratie, security by design, least privilege en minimale gegevensexports (NF-PS-01, NF-PS-02, NF-PS-03, NF-PS-07, NF-PS-08, FN-EXP-04).
- Onderhoudbaarheid - Het gebruik van onderhoudbare en ondersteunde technologie (NF-MA-01).
- Data-integriteit - Gelijktijdig gebruik zonder overschrijding van de capaciteit, dubbele registraties of inconsistente gegevens (NF-BDI-01).

In @tbl:initial-solution-screening is de initiële beoordeling weergegeven. Een + geeft aan dat er voldoende bewijs is voor ondersteuning van de requirements binnen de groep. Een ? geeft aan dat een of meer requirements niet of slechts gedeeltelijk zijn geverifieerd. Een - geeft aan dat de onderzochte functionaliteit op ten minste één punt niet aansluit op een Must-requirement.

| Oplossing | Tijdslots | Reg. | Docent | Context | Priv&Sec | Onderh. | Data |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BS Groups | - | + | + | + | - | ? | - |
| Calendly | + | ? | ? | - | ? | ? | ? |
| SimplyBook.me | + | ? | ? | - | ? | ? | ? |
| Cal.com | + | ? | ? | - | ? | ? | ? |
| TimeEdit | ? | + | ? | ? | ? | ? | ? |
| Xedule | ? | ? | ? | ? | ? | + | ? |
| Zoom LTI Pro / Easy Scheduler | - | ? | ? | + | ? | ? | ? |
| Microsoft Bookings | + | ? | ? | - | ? | ? | ? |
| ConexED | ? | ? | ? | ? | ? | ? | ? |
| Academy Attendance | ? | + | + | + | ? | + | ? |
| RegisterBlast | ? | ? | + | + | ? | + | ? |
| Maatwerkoplossing* | + | + | + | + | + | + | + |

: Initiële screening van overwogen oplossingen tegen gegroepeerde Must-requirements {#tbl:initial-solution-screening column-widths="25,10,10,10,10,10,10,10"}

\* Bij de maatwerkoplossing betreft de beoordeling een initiële inschatting van de technische haalbaarheid. Dit betekent niet dat de functionaliteit al is gerealiseerd of gevalideerd.

Voor TimeEdit, Xedule en ConexED biedt de beschikbare documentatie onvoldoende aanknopingspunten voor de combinatie van de beoogde registratieworkflow en Brightspace-integratie. Dit betekent niet dat deze oplossingen aantoonbaar niet aan de requirements voldoen.

Academy Attendance en RegisterBlast bieden registratiefunctionaliteit specifiek voor het hoger onderwijs en beschikken over een gedocumenteerde Brightspace-integratie. Samen met de maatwerkoplossing vormen zij de shortlist voor verdere evaluatie:

- Academy Attendance.
- RegisterBlast.
- Maatwerk.

### Academy Attendance

Academy Attendance [@yournextconcepts] is specifiek ontwikkeld voor het hoger onderwijs en beschikt over een gedocumenteerde Brightspace-integratie. Daarnaast biedt de leverancier informatie over hosting binnen Europa en de verwerking van persoonsgegevens.

Academy Attendance biedt persoonlijke overzichten voor studenten, docenten en beheerders. Verschillende onderdelen sluiten aan op de behoeften van de Sign-Up Tool, waaronder studentenregistratie, capaciteitsbeheer en rolafhankelijke informatie.

Hoewel Xedule en Your Next Concepts hebben aangekondigd te gaan fuseren, bieden hun producten momenteel verschillende functionaliteit. Academy Attendance en Xedule worden daarom afzonderlijk beoordeeld, zonder ervan uit te gaan dat functionaliteit van het ene product ook beschikbaar is in het andere [@xdMerger].

### RegisterBlast

RegisterBlast [@registerblast] is eveneens ontwikkeld voor het hoger onderwijs en ondersteunt examenplanning, evenementenplanning en materiaalplanning. Het product biedt onder andere registratiemogelijkheden, deadlines, herplanning en rapportages. Daarnaast ondersteunt RegisterBlast LTI 1.3 en SSO.

De Brightspace-integratie maakt dit een interessante kandidaat. Er blijven echter vragen over hosting, privacy en de mate waarin de beoogde assessmentworkflow van de Hanze wordt ondersteund.

### Maatwerk

Een ander alternatief is het ontwikkelen van een eigen Sign-Up Tool binnen de Hanze. Een maatwerkoplossing kan specifiek op de requirements worden afgestemd, binnen de bestaande technische en organisatorische mogelijkheden.

Het belangrijkste voordeel is de controle over de functionaliteit en technische implementatie. Het datamodel, de gebruikerservaring, privacy, security en Brightspace-integratie kunnen worden vormgegeven op basis van de requirements.

Daartegenover staan aanvullende technische en organisatorische verantwoordelijkheden. De Hanze moet de Brightspace-integratie veilig implementeren, gebruikers en rollen koppelen aan de applicatie en rekening houden met privacy, security, dataminimalisatie en toegangsbeheer.

Bij de verdere beoordeling spelen daarom naast de ontwikkelinspanning ook eigenaarschap, onderhoud, doorontwikkeling en operationele kosten een rol.

Het Hanze-kader voor nieuwe applicaties en systemen geeft de voorkeur aan SaaS-oplossingen. Afwijkingen hiervan moeten per implementatietraject worden beoordeeld en gemotiveerd [@hanze2026applicatiekader, pp. 5-6].

## Conclusie

Het initiële onderzoek levert nog geen voorkeursoplossing op, maar wel een selectie van alternatieven die voldoende aanleiding geven voor verder onderzoek.

Academy Attendance en RegisterBlast bieden registratiefunctionaliteit voor het hoger onderwijs en beschikken over gedocumenteerde Brightspace-integraties. Maatwerk biedt de mogelijkheid om de oplossing specifiek op de requirements af te stemmen, maar brengt aanvullende technische en organisatorische verantwoordelijkheden met zich mee.

In @sec:mca-vergelijking worden de drie alternatieven verder beoordeeld op basis van de requirements en praktische en organisatorische afwegingen.