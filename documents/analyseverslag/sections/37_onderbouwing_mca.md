# Onderbouwing Multi-Criteria Analyse {#sec:mca}

Deze bijlage bevat de onderbouwing van de Multi-Criteria Analyse. Per beoordelingscriterium worden de drie alternatieven beoordeeld, waarbij de score, onderbouwing en gebruikte bronnen worden weergegeven. De beoordelingsmethode is beschreven in hoofdstuk 8.

## Event- en tijdslotbeheer

### FN-ETM-01 – Creëer sign-upevents

**Requirement:** Het systeem laat geautoriseerde medewerkers sign-upevents creëren.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een invoerformulier en een datamodel kunnen het aanmaken van evenementen faciliteren; autorisatie kan de toegang beperken tot bevoegde medewerkers. | [@djangoForms; @djangoModels; @djangoAuth] |
| Academy Attendance | 3 | Het configuratieformulier en de productdemonstratie tonen het aanmaken van een inschrijfoptie voor een onderwijsactiviteit, inclusief opening, sluiting en maximumaantal. De vervolgens gepubliceerde activiteit is voor studenten inschrijfbaar. Het zelfstandig opzetten van een volledige reeks tijdslots wordt afzonderlijk getoetst bij FN-ETM-03 en FN-DRO-04. | [@aaRegistrationSettingsImage; @aaProductDemo; @aaRegistrations] |
| RegisterBlast | 3 | De docent kan via de Submission Builder een afzonderlijk examen met een eigen registratie aanmaken binnen de course. Een exam submission is daarmee een zelfstandig herkenbaar registratieobject. Publicatie en toetscentrumgoedkeuring worden afzonderlijk beoordeeld bij FN-DRO-04. | [@rbOCCFaculty; @rbBinghamtonFaculty; @rbPSUExamSetup] |

: Beoordeling FN-ETM-01 {#tbl:mca-fn-etm-01 column-widths="18,8,50,24"}

### FN-ETM-02 – Vastleggen van metadata

**Requirement:** Het systeem laat medewerkers basisinformatie vastleggen: naam, datum, tijd, locatie, docent en course of module.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een datamodel kan naam, datum, tijd, locatie, docent en course of module vastleggen. Relaties kunnen de koppeling met gebruikers en courses ondersteunen. | [@djangoModels] |
| Academy Attendance | 3 | Het medewerkersoverzicht toont per afspraak naam, datum, begin- en eindtijd, groep, docent en lokaal. Het demonstratiebeeld van een vak toont afzonderlijke tabs voor lessen en afspraken. De productdocumentatie beschrijft vak- en groepsgebonden onderwijsactiviteiten. | [@aaAssessmentOverviewImage; @aaProductDemo; @aaExamLogistics; @aaRadboudCase] |
| RegisterBlast | 3 | De exam submission bevat naam, course/sectie, docentgegevens, datum, tijdvenster en duur. De registratie bevat de toetslocatie; beheerders kunnen toetslocaties configureren. Daarmee zijn de basisgegevens beschikbaar binnen dezelfde examenworkflow. De vrije keuze van een willekeurig lokaal per assessment, los van toetslocaties, is niet geverifieerd. | [@rbUNLVFaculty; @rbPSUExamSetup; @rbSouthPlains; @rbMississippiProcurement] |

: Beoordeling FN-ETM-02 {#tbl:mca-fn-etm-02 column-widths="18,8,50,24"}

### FN-ETM-03 – Gereserveerde tijd opdelen in tijdslots

**Requirement:** Het systeem laat medewerkers de gereserveerde tijd opdelen in meerdere registratiemomenten.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Applicatielogica kan beschikbaarheidsperioden opdelen in tijdslots en die opslaan. Rekening houden met tijdzones, randgevallen en overlappende perioden vereist eigen implementatie en tests. | [@djangoModels; @djangoTimezones] |
| Academy Attendance | ? | De assessmentworkflow toont afzonderlijk boekbare tijdslots. De leverancier beschrijft dat de automatische planning vanuit EduTasQ wordt doorgezet. Het gebruik of de beschikbaarheid van EduTasQ bij Hanze is niet bevestigd. Het zelfstandig opdelen van gereserveerde tijd in Academy Attendance is daarom nog niet geverifieerd. | [@aaAssessmentPlanning; @aaAssessmentSlotsImage; @edutasqAssessmentPlanning; @aaAssessmentVisibility]; interview AA (12:26–14:54) |
| RegisterBlast | 1–3 | Een docent kan een tijdvenster en toetsduur instellen, waarna studenten beschikbare startmomenten kiezen. Dit ondersteunt een deel van het opdelen van een periode in registratiemomenten. UC San Diego gebruikt vaste intervallen van 30 minuten, onafhankelijk van de toetsduur; afzonderlijke niet-overlappende slots op basis van exclusieve docentbeschikbaarheid zijn niet bevestigd. | [@rbUCSDInstructor; @rbUNLVFaculty; @rbMississippiProcurement] |

: Beoordeling FN-ETM-03 {#tbl:mca-fn-etm-03 column-widths="18,8,50,24"}

### FN-ETM-04 – Capaciteit van tijdslots

**Requirement:** Binnen een event moet het mogelijk zijn om de capaciteit van tijdslots te bepalen. De oplossing moet zowel individuele als groepsregistraties ondersteunen, bijvoorbeeld één of meerdere studenten per tijdslot.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een capaciteitsveld per tijdslot maakt zowel individuele als groepsregistraties mogelijk. Een transactionele capaciteitscontrole kan overboeking voorkomen. | [@djangoModels; @djangoTransactions; @postgresqlLocking] |
| Academy Attendance | 3 | De assessmentworkflow beschrijft individuele en groepsafspraken met configureerbare aantallen plaatsen. De inschrijfconfiguratie en demonstratie tonen een maximumaantal inschrijvingen. Hiermee is capaciteit per afspraak ondersteund. | [@aaAssessmentVisibility; @aaRegistrationSettingsImage; @aaProductDemo] |
| RegisterBlast | 1–3 | Het toetscentrum kan meerdere plaatsen per tijdstip en capaciteit per locatie hanteren. Dat ondersteunt groepsgewijze boeking op een tijdstip, maar capaciteit is gedeeld met andere examens; een afzonderlijke instelbare capaciteit per slot van één assessment is niet geverifieerd. | [@rbMississippiProcurement; @rbBinghamtonFAQ; @rbUCSDInstructor] |

: Beoordeling FN-ETM-04 {#tbl:mca-fn-etm-04 column-widths="18,8,50,24"}

### FN-ETM-06 – Markeer pauzes als niet registreerbaar

**Requirement:** Docenten moeten een pauze kunnen nemen. Tijdens deze momenten kunnen studenten zich niet registreren.

**Prioriteit:** Should  
**Gewicht:** 20

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Pauzes kunnen als niet-registreerbare perioden worden gemodelleerd. Applicatielogica kan registratie in deze perioden blokkeren. | [@djangoModels] |
| Academy Attendance | 3 | Een studentenoverzicht bij de assessmentplanning toont afzonderlijk boekbare afspraken met een duur van dertig minuten en een tussenruimte van tien minuten, bijvoorbeeld 09:00–09:30 en 09:40–10:10. Tussen deze afspraken is in het getoonde overzicht geen registratiemoment aangeboden. Beschikbaarheid van docenten wordt meegenomen in de planning. Hiermee is ondersteuning van niet-boekbare tussenperioden in de gedocumenteerde afspraakworkflow aangetoond; een apart pauzeobject is geen requirement. Zelfstandig aanmaken van deze planning is afzonderlijk niet geverifieerd (FN-ETM-03/FN-DRO-04). | [@aaAssessmentSlotsImage; @aaAssessmentPlanning; @edutasqAssessmentPlanning] |
| RegisterBlast | ? | Beheerders kunnen openingstijden en geblokkeerde datums van toetslocaties instellen. Het docentenformulier biedt één dagelijkse tijdrestrictie binnen het toetsvenster. Niet vastgesteld is of een docent of functioneel manager voor één assessment ook afzonderlijke niet-boekbare pauzes binnen dezelfde dag kan instellen zonder andere examens te beïnvloeden. Locatieopeningstijden en geblokkeerde datums zijn geen bewijs voor een pauze binnen een assessmentdag; daarom blijft de ondergrens nul. | [@rbMississippiProcurement; @rbUNLVFaculty; @rbUCSDInstructor] |

: Beoordeling FN-ETM-06 {#tbl:mca-fn-etm-06 column-widths="18,8,50,24"}

### FN-ETM-07 – De registratie heeft een openings- en sluitingstijd

**Requirement:** De registratie moet op vooraf bepaalde tijdstippen geopend en gesloten kunnen worden.

**Prioriteit:** Should  
**Gewicht:** 20

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Openings- en sluitingstijdstippen kunnen worden opgeslagen en bij iedere registratieactie worden gecontroleerd. De controle moet ook aan de serverkant plaatsvinden. | [@djangoModels; @djangoTimezones] |
| Academy Attendance | 3 | De configuratie en demonstratie tonen instelbare openings- en sluitingsmomenten; de Radboudumc-casus bevestigt dat de inschrijfperiode in de praktijk wordt gebruikt. | [@aaRegistrationSettingsImage; @aaProductDemo; @aaAssessmentVisibility; @aaRadboudCase] |
| RegisterBlast | 1–3 | De docenteninterface stelt de periode vast waarin het examen wordt afgenomen. Praktijkgidsen tonen een uiterste boekingstijd vóór de afspraak. Een registratiesluiting is daarmee deels aangetoond, maar een per event vrij instelbare openingsdatum én sluitingsdatum voor inschrijvingen, onafhankelijk van het toetsvenster, niet. | [@rbUNLVFaculty; @rbWisconsinStudent; @rbSouthPlains] |

: Beoordeling FN-ETM-07 {#tbl:mca-fn-etm-07 column-widths="18,8,50,24"}

### FN-ETM-08 / FN-SR-02 – Configureerbare en gehandhaafde annuleringsdeadline

**Requirement FN-ETM-08:** Er moet een annuleringsdeadline komen die losstaat van de registratiedeadline (FN-SR-02).  
**Requirement FN-SR-02:** Het systeem staat studenten toe hun registratie te annuleren tot de ingestelde annuleringsdeadline. Na het verstrijken van deze deadline is zelfstandig annuleren niet meer mogelijk (FN-ETM-08).

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een afzonderlijk configureerbare annuleringsdeadline kan worden opgeslagen en bij een annuleringsactie aan de serverkant worden gehandhaafd. De registratiesluiting blijft onafhankelijk. | [@djangoModels; @djangoTimezones] |
| Academy Attendance | 1–3 | De inschrijfoptie heeft een opening en sluiting; de demonstratie van een vakinschrijving toont dat studenten zelf tot de vermelde uitschrijfdatum kunnen annuleren. In dit voorbeeld valt die datum samen met de inschrijfdeadline; Radboudumc gebruikt eveneens één tijdsgrens. Annulering met een tijdsgrens is dus gedeeltelijk aangetoond in de inschrijfmodule. Een afzonderlijke eerdere annuleringsdeadline en handhaving daarvan in de afspraakworkflow blijven niet geverifieerd. | [@aaRegistrationSettingsImage; @aaRegistrationStudentImage; @aaProductDemo; @aaRadboudCase] |
| RegisterBlast | 1–3 | Zelfstandig annuleren van een examenafspraak en handhaving van lokale annuleringsvoorwaarden zijn gedocumenteerd. Annuleren onder beperkingen is daarmee aangetoond. Niet geverifieerd is of het examenevent een zelfstandig configureerbare annuleringsdeadline kan hebben die eerder ligt dan de registratiesluiting. | [@rbIndianaStudent; @rbWisconsinStudent; @rbBinghamtonStudents] |

: Beoordeling FN-ETM-08 / FN-SR-02 {#tbl:mca-fn-etm-08-fn-sr-02 column-widths="18,8,50,24"}

### FN-ETM-09 – Tijdslotstatus tonen

**Requirement:** De status van een tijdslot moet zichtbaar zijn (beschikbaar, gedeeltelijk beschikbaar, vol of niet beschikbaar).

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Op basis van capaciteit, het aantal actieve registraties en beschikbaarheid kan de applicatie de status en resterende capaciteit van elk tijdslot bepalen. | [@djangoModels; @djangoQueries] |
| Academy Attendance | 2–3 | Het assessmentoverzicht toont volle en ingeschreven afspraken, realtime beschikbaarheid en aantallen vrije plaatsen. De medewerkersconfiguratie toont capaciteit en inschrijfaantal. Deze informatie dekt het grootste deel van de gevraagde statusinformatie. Niet alle statussen (in het bijzonder niet-beschikbaar) zijn binnen dezelfde afspraakworkflow voor beide rollen bevestigd. | [@aaAssessmentSlotsImage; @aaAssessmentVisibility; @aaRegistrationStudentImage; @aaRegistrationSettingsImage] |
| RegisterBlast | 1–3 | Studenten kunnen beschikbare datums en startmomenten zien; datums sluiten wanneer capaciteit is bereikt. Een weergave van alle afzonderlijke slots met de vier gevraagde statussen én het aantal resterende plaatsen voor beide rollen is niet vastgesteld. | [@rbSouthPlains; @rbWisconsinStudent; @rbTAMUSAFaculty] |

: Beoordeling FN-ETM-09 {#tbl:mca-fn-etm-09 column-widths="18,8,50,24"}

### FN-ETM-11 – Terugkerende of herbruikbare eventstructuren

**Requirement:** Het systeem ondersteunt het hergebruiken, kopiëren of opnieuw aanmaken van eerdere events voor nieuwe studiejaren.

**Prioriteit:** Could  
**Gewicht:** 12

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een eerdere eventconfiguratie kan worden gekopieerd naar een nieuw evenement, zonder de eerdere registraties over te nemen. | [@djangoModels; @djangoQueries] |
| Academy Attendance | ? | Nieuwe activiteiten voor opvolgende onderwijsperioden zijn mogelijk. Niet vastgesteld is of een eerder evenement met de bijbehorende instellingen en afspraken rechtstreeks kan worden gekopieerd of hergebruikt. | [@aaRegistrations; @aaRadboudCase] |
| RegisterBlast | 3 | Portland State University documenteert Clone om een eerdere examenaanvraag als sjabloon te gebruiken, met nieuwe naam, datums en doelgroep. Daarmee is het hergebruik van eventstructuren in dezelfde workflow aangetoond. | [@rbPSUExamSetup; @rbVirginiaTech] |

: Beoordeling FN-ETM-11 {#tbl:mca-fn-etm-11 column-widths="18,8,50,24"}

### FN-ETM-12 – Rollende vrijgave van tijdslots

**Requirement:** Het systeem ondersteunt een rollende vrijgave van tijdslots, zodat er geen of weinig gaten in het rooster van de docent ontstaan.

**Prioriteit:** Could  
**Gewicht:** 12

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Applicatielogica kan volgende slots op basis van bezetting vrijgeven. De implementatie vereist expliciete regels voor annulering, wijziging, geblokkeerde slots en gelijktijdige boekingen. Technische haalbaarheid is aannemelijk; inspanning en randgevallen worden kwalitatief meegewogen en de werking moet worden getest. | [@djangoTransactions; @postgresqlLocking] |
| Academy Attendance | ? | Het openen van inschrijfopties op ingestelde tijdstippen en een wachtrij bij volle activiteiten zijn gedocumenteerd. De wachtrij meldt een vrijgekomen plek, maar toont geen vrijgave van een volgend tijdslot op basis van de bezetting van eerdere tijdslots. Deze functie blijft niet geverifieerd. | [@aaRegistrations; @aaAssessmentVisibility] |
| RegisterBlast | ? | Registraties zijn gebonden aan beschikbaarheid en toetscentrumcapaciteit. Niet vastgesteld is of latere tijdslots afhankelijk van de bezetting van eerdere tijdslots worden vrijgegeven om gaten in een assessmentplanning te voorkomen. | [@rbUCSDInstructor; @rbSouthPlains] |

: Beoordeling FN-ETM-12 {#tbl:mca-fn-etm-12 column-widths="18,8,50,24"}

## Studentregistratie

### FN-SR-01 – Registreren voor een tijdslot

**Requirement:** Studenten moeten zich kunnen registreren voor een tijdslot.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een registratie kan worden gekoppeld aan een student en tijdslot. Autorisatie, beschikbaarheid en capaciteit kunnen transactioneel worden gecontroleerd voordat de registratie wordt opgeslagen. | [@djangoModels; @djangoTransactions; @postgresqlLocking] |
| Academy Attendance | 3 | De leverancier beschrijft dat studenten zelfstandig een beschikbaar assessmenttijdslot kunnen kiezen. Het assessmentoverzicht toont volle en ingeschreven afspraken met afzonderlijke tijdstippen. De documentatie noemt daarnaast expliciet één-op-één afspraken als mogelijke toepassing van de inschrijfmodule. | [@aaAssessmentVisibility; @aaAssessmentSlotsImage; @aaOnlineAppointments] |
| RegisterBlast | 3 | Studenten kiezen het examen, een beschikbare datum en tijd en voltooien de registratie. De concrete praktijkhandleiding van Texas A&M toont dit binnen de coursegekoppelde examenworkflow. | [@rbWisconsinStudent; @rbTAMUSAFaculty; @rbBinghamtonStudents] |

: Beoordeling FN-SR-01 {#tbl:mca-fn-sr-01 column-widths="18,8,50,24"}

### FN-SR-04 – Registratie wijzigen

**Requirement:** Studenten kunnen hun bestaande registratie, binnen de geldende annuleringsregels, rechtstreeks wijzigen naar een ander beschikbaar tijdslot, zonder eerst hun registratie te hoeven annuleren.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een bestaande registratie kan binnen de geldende registratieregels transactioneel worden gewijzigd. Bij een mislukte wijziging kan de oorspronkelijke registratie behouden blijven. | [@djangoTransactions; @postgresqlLocking] |
| Academy Attendance | 1–3 | De leverancier beschrijft zelfstandige wijziging en annulering van inschrijvingen. Deze ondersteuning is relevant voor het wisselen van een tijdslot. Annuleren en een ander slot boeken kan een mogelijke workaround zijn zolang de regels dat toelaten, maar rechtstreeks en zonder verlies van de bestaande registratie wisselen is niet bevestigd. | [@aaRegistrations; @aaProductDemo] |
| RegisterBlast | 3 | De student kan in de examenworkflow met een afzonderlijke reschedule-actie rechtstreeks een andere afspraak kiezen. Lokale annulerings- en wijzigingsregels bepalen tot wanneer dit kan. De definitieve requirement beoordeelt rechtstreeks wijzigen binnen de geldende annuleringsregels; scheiding van de annulerings- en registratiedeadline wordt afzonderlijk beoordeeld. | [@rbWisconsinStudent; @rbIndianaStudent; @rbBinghamtonStudents] |

: Beoordeling FN-SR-04 {#tbl:mca-fn-sr-04 column-widths="18,8,50,24"}

### FN-SR-05 – Eigen registratie bekijken

**Requirement:** Studenten kunnen de eigen registratie inzien.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | De applicatie kan registraties selecteren op de geauthenticeerde gebruiker en uitsluitend diens eigen registratie weergeven. | [@djangoAuth; @djangoQueries] |
| Academy Attendance | 3 | Het assessmentoverzicht toont een eigen inschrijving bij een afspraak; de demonstratie toont een centraal inschrijfoverzicht en eigen inschrijfhistorie. De D2L-vermelding bevestigt inzicht in eigen inschrijvingen. | [@aaAssessmentSlotsImage; @aaProductDemo; @aaD2lIntegration] |
| RegisterBlast | 3 | Studenten kunnen hun eigen exam appointments en registratiegegevens terugzien in het dashboard en de bevestiging. | [@rbWisconsinStudent; @rbIndianaStudent] |

: Beoordeling FN-SR-05 {#tbl:mca-fn-sr-05 column-widths="18,8,50,24"}

### FN-SR-07 – Sign-upevents alleen zichtbaar wanneer relevant

**Requirement:** Een sign-upevent moet alleen zichtbaar zijn voor een student wanneer het relevant is voor de courses of modules die deze student volgt.

**Prioriteit:** Should  
**Gewicht:** 20

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | De coursecontext uit de LTI-launch kan worden gebruikt om zichtbaarheid en toegang van evenementen op de server te beperken. | [@1edtechLtiImplementation; @d2lLtiSecurity; @djangoQueries] |
| Academy Attendance | 1–3 | Studenten krijgen een gepersonaliseerde selectie van geldige assessmenttijdslots. Het inschrijfformulier beperkt toegang tot gekozen groepen; de Radboudumc-casus bevestigt dat groepen bepalen voor welk onderwijs een student zich mag inschrijven. Een groep hoeft geen klas te zijn. Niet bevestigd is of alle niet-relevante events worden verborgen en hoe groepen aan Brightspace-courses worden gekoppeld. | [@aaAssessmentVisibility; @aaRegistrations; @aaRegistrationSettingsImage; @aaRadboudCase; @aaD2lIntegration] |
| RegisterBlast | 3 | De praktische handleiding van Portland State University stelt expliciet dat alleen studenten die in de gekoppelde course zijn ingeschreven deze kunnen zien bij het boeken. Daarnaast zijn zichtbaarheid en boeken voor een selectie van studenten instelbaar. Dit is bewijs in de Exam Scheduling-workflow; Brightspace-rostersynchronisatie is afzonderlijk gedocumenteerd. De feitelijke Hanze-configuratie moet nog worden gevalideerd. | [@rbPSUExamSetup; @rbMinnState; @rbOCCFaculty] |

: Beoordeling FN-SR-07 {#tbl:mca-fn-sr-07 column-widths="18,8,50,24"}

### FN-SR-09 – Eén registratie per student.

**Requirement:** Studenten kunnen zich maar één keer registreren.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een unieke constraint op de combinatie student en evenement voor actieve registraties kan dubbele actieve registraties voorkomen, ook bij gelijktijdige verzoeken. | [@postgresqlConstraints] |
| Academy Attendance | 3 | De leverancier noemt expliciet de mogelijkheid om maximaal één assessmenttijdslot uit een reeks te kiezen. Een aanvullende afbeelding bij een voorkeurenworkflow toont instelbare minimum- en maximumaantallen; deze afbeelding bevestigt het bestaan van inschrijfregels, maar is op zichzelf geen bewijs voor directe afspraakinschrijvingen. | [@aaAssessmentVisibility; @aaBusinessRules; @aaBusinessRulesImage] |
| RegisterBlast | ? | Studenten boeken een afzonderlijke examenafspraak. Geen bron beschrijft of een tweede actieve registratie voor dezelfde student en dezelfde exam submission wordt geweigerd. Verschillende examens boeken is geen bewijs voor of tegen deze beperking. | [@rbWisconsinStudent; @rbTAMUSAFaculty] |

: Beoordeling FN-SR-09 {#tbl:mca-fn-sr-09 column-widths="18,8,50,24"}

## Docent- en regisseurfunctionaliteit

### FN-DRO-02 – Groepsindelingsoverzicht per tijdslot

**Requirement:** De tool moet een overzicht geven van alle tijdslots, inclusief geregistreerde studenten en de resterende capaciteit.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Via relaties en queries kunnen alle tijdslots, de geregistreerde studenten en de resterende capaciteit worden weergegeven aan geautoriseerde medewerkers. | [@djangoModels; @djangoQueries; @djangoAuth] |
| Academy Attendance | 2–3 | Het afsprakenoverzicht toont geregistreerde studenten per afspraak, groep, datum en tijd. Bezetting en capaciteit worden in de inschrijfmodule getoond. Niet vastgesteld is of het overzicht ook alle lege tijdslots en resterende capaciteit per tijdslot toont. Dit rechtvaardigt grotendeels aangetoonde ondersteuning, geen volledig bevestigde Must. | [@aaAssessmentOverviewImage; @aaAssessmentPlanning; @aaRegistrationSettingsImage; @aaAssessmentVisibility] |
| RegisterBlast | 2–3 | De Professor Portal toont geregistreerde studenten per afspraak met status en begin- en eindtijden. De kern van het overzicht is aanwezig. Niet vastgesteld is of ook alle lege tijdslots en resterende capaciteit per tijdslot binnen hetzelfde event zichtbaar zijn. | [@rbTAMUSAFaculty; @rbExams] |

: Beoordeling FN-DRO-02 {#tbl:mca-fn-dro-02 column-widths="18,8,50,24"}

### FN-DRO-03 – Eventbeschrijving

**Requirement:** De tool biedt ruimte voor voorbereidingsinformatie voor studenten, zoals informatie over de activiteit, eisen of andere statusinformatie.

**Prioriteit:** Could  
**Gewicht:** 8

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een beschrijvingsveld kan voorbereidingsinformatie opslaan, die vervolgens aan studenten wordt getoond. | [@djangoModels; @djangoForms] |
| Academy Attendance | 3 | De leverancier beschrijft een notificatietype voor geplande activiteiten waarmee studenten vooraf details, bronnen en opdrachten kunnen ontvangen. Ook worden eigen berichten en links ondersteund bij verschillende notificaties; afspraken en assessments zijn opgenomen in de inschrijfnotificaties. Dit biedt de gevraagde voorbereidingsinformatie vóór de activiteit. Een afzonderlijk beschrijvingsveld in de rubriek is niet vereist. | [@aaNotifications; @aaRegistrations; @aaAssessmentVisibility] |
| RegisterBlast | 3 | UNLV documenteert dat de bij het afzonderlijke examen ingevoerde toegestane materialen zichtbaar zijn in de inschrijfbevestiging voor de student. De studentenhandleiding toont een exam guideline die tijdens het boeken moet worden geaccepteerd. Daarmee kan eventgebonden voorbereidingsinformatie voorafgaand aan het examen worden gegeven. | [@rbUNLVFaculty; @rbWisconsinStudent; @rbSouthPlains] |

: Beoordeling FN-DRO-03 {#tbl:mca-fn-dro-03 column-widths="18,8,50,24"}

### FN-DRO-04 – Een event instellen

**Requirement:** De regisseur, functioneel manager of docent moet een event zonder technische hulp kunnen opzetten.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een gebruikersinterface met formulieren, validatie en begeleiding kan medewerkers zelfstandig evenementen laten configureren. Gebruiksvriendelijkheid moet nog worden ontworpen en getest. | [@djangoForms] |
| Academy Attendance | 1–3 | In de demonstratie configureert een medewerker zelfstandig een inschrijfoptie met beschikbare instellingen. De gepubliceerde assessmentworkflow gebruikt echter een uit EduTasQ doorgezette planning. Niet bevestigd is of een regisseur, functioneel manager of docent de volledige reeks afspraken zelfstandig kan opzetten en publiceren zonder externe afhankelijkheid. | [@aaProductDemo; @aaRegistrationSettingsImage; @aaAssessmentPlanning; @edutasqAssessmentPlanning; @aaExamLogistics]; interview AA (15:04–16:18) |
| RegisterBlast | 1–3 | Docenten kunnen een exam submission zonder programmeerwerk opzetten. Bij beschreven instellingen beoordelen toetscentrummedewerkers de aanvraag en beheren zij bepaalde wijzigingen. Een administrator configureert locaties, openingstijden en capaciteit. Zelfstandig opzetten en publiceren van de gehele assessmentplanning door de beoogde rol zonder externe afhankelijkheid is niet bevestigd. | [@rbUCSDInstructor; @rbTAMUSAFaculty; @rbMississippiProcurement; @rbUNLVFaculty] |

: Beoordeling FN-DRO-04 {#tbl:mca-fn-dro-04 column-widths="18,8,50,24"}

### FN-DRO-05 – Overzicht van alle deelnemers aan een event

**Requirement:** Geautoriseerde docenten kunnen alle geregistreerde deelnemers van een evenement inzien wanneer zij betrokken zijn bij de uitvoering ervan, ook als deze studenten normaal gesproken door een andere docent worden begeleid.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Eventgebonden autorisatie kan betrokken docenten toegang geven tot alle registraties van dat evenement, onafhankelijk van de reguliere docent-studentrelatie. | [@djangoAuth; @djangoQueries] |
| Academy Attendance | 2–3 | Het medewerkersoverzicht van alle afspraken toont inschrijvingen bij afspraken met verschillende docenten, inclusief zoek- en sorteermogelijkheden. Dit ondersteunt een gezamenlijk deelnemersoverzicht; de precieze toegangsrechten van iedere betrokken docent over de hele reeks zijn niet geverifieerd. | [@aaAssessmentOverviewImage; @aaAssessmentVisibility; @aaPrivacy2021, § 3.3] |
| RegisterBlast | 1–3 | De Professor Portal toont geregistreerde studenten voor het betreffende examen; docenten en onderwijsassistenten kunnen vanuit een course aanvragen indienen. Niet vastgesteld is of alle betrokken docenten de registraties van hetzelfde event kunnen zien, ook buiten de eigen studenten. | [@rbTAMUSAFaculty; @rbBinghamtonFaculty] |

: Beoordeling FN-DRO-05 {#tbl:mca-fn-dro-05 column-widths="18,8,50,24"}

### FN-DRO-07 – Studenten handmatig registreren

**Requirement:** Docenten en regisseurs kunnen een student handmatig registreren voor een event of tijdslot.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 2–3 | Voor reeds bekende, geautoriseerde studenten binnen de course kan een medewerker een tijdslot boeken met dezelfde transactionele controles als bij zelfregistratie. Het grootste deel van de functionaliteit is technisch haalbaar. NRPS kan ook studenten beschikbaar stellen die de tool nog niet hebben gebruikt, mits de benodigde extension en classlist-instellingen zijn ingeschakeld. Toegang tot de volledige relevante deelnemerslijst in de Hanzeomgeving is nog niet bevestigd. | [@d2lNrps; @djangoTransactions] |
| Academy Attendance | ? | Het demonstratieformulier bevat een instelling om studenten van een geroosterde groep in te schrijven. Ook beschrijft de leverancier handmatig toewijzen aan klassen. Individuele aanwezigheidsregistratie is hiervan onderscheiden. Niet geverifieerd is of een bevoegde docent of regisseur één specifieke student rechtstreeks aan een gekozen afspraak of tijdslot kan toevoegen. Groepsinschrijving of handmatig toewijzen aan een klas volstaat niet als bewijs dat een medewerker de individuele boeking in de beoogde workflow kan uitvoeren. | [@aaProductDemo; @aaClassAllocation; @aaExamLogistics] |
| RegisterBlast | 3 | Binghamton University documenteert dat docenten via RegisterBlast afspraken namens hun studenten kunnen maken op verschillende datums en tijden, en dat docenten in de praktijk afspraken kunnen wijzigen. Studenten kunnen in diezelfde examenworkflow ook zelf een tijd kiezen wanneer dit is toegestaan. De precieze schermstappen en de bevoegdheden in Hanze zijn niet getest. | [@rbBinghamtonFAQ; @rbBinghamtonStudents; @rbBinghamtonFaculty] |

: Beoordeling FN-DRO-07 {#tbl:mca-fn-dro-07 column-widths="18,8,50,24"}

### FN-DRO-09 – Events bewerken en verwijderen

**Requirement:** Events moeten kunnen worden bewerkt en verwijderd, met waarborgen voor open registraties.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Bewerken en verwijderen kan via autorisatie, validatie en transactionele wijzigingen. De applicatie kan destructieve handelingen blokkeren of expliciete bevestiging vereisen bij bestaande registraties. | [@djangoAuth; @djangoForms; @djangoTransactions] |
| Academy Attendance | 1–3 | Het wijzigen van activiteitstijd en capaciteit is gedocumenteerd. Hiermee is een deel van het beheer aangetoond. Een planningsafbeelding toont waarschuwingen bij conflicterende docentplanning, maar geen verwijderprocedure of gevolgen en waarborgen bij reeds bestaande inschrijvingen. Niet vastgesteld is of ook veilig wijzigen en verwijderen van het volledige evenement binnen de afspraakworkflow mogelijk is. | [@aaRegistrations; @aaAssessmentPlanning; @aaAssessmentConflictImage] |
| RegisterBlast | 1–3 | De docent kan bestaande examenaanvragen wijzigen, maar in diverse configuraties zijn wijzigingen aan toetsvenster en duur na indiening beperkt. Portland State beschrijft dat een gewijzigde duur niet doorwerkt in reeds geboekte afspraken en dat een nieuw examen met herinschrijving nodig kan zijn. Bewerken is daarmee beperkt aantoonbaar; veilig verwijderen en wijzigen met verwerking van actieve registraties is niet aangetoond. De lokale beperkingen bewijzen niet dat een andere inrichting of bevoegde beheerdersrol die functionaliteit niet kan ondersteunen. | [@rbPSUExamSetup; @rbUNLVFaculty; @rbTAMUSAFaculty] |

: Beoordeling FN-DRO-09 {#tbl:mca-fn-dro-09 column-widths="18,8,50,24"}

### FN-DRO-10 – Eventstatus beheren

**Requirement:** Regisseurs en docenten moeten de status van een event kunnen wijzigen, bijvoorbeeld naar concept, open, gesloten of gearchiveerd.

**Prioriteit:** Could  
**Gewicht:** 9

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een statusveld en gecontroleerde statusovergangen kunnen de levenscyclus van een evenement ondersteunen. | [@djangoModels] |
| Academy Attendance | 1–3 | Openen en sluiten van inschrijfopties op ingestelde tijdstippen is gedocumenteerd en vormt een aantoonbaar deel van de levenscyclus. De leverancier beschrijft ook archivering van toetsinformatie, maar niet het beheer van een volledig eventarchief. Niet vastgesteld is of de bevoegde medewerker de relevante levenscyclus van de rubriek of het evenement kan beheren (bijvoorbeeld concept, open, gesloten en archief). De precieze statuslabels hoeven niet overeen te komen. | [@aaRegistrations; @aaExamLogistics] |
| RegisterBlast | 1–3 | De exam submission kent aanmaak, indiening en lokale goedkeuring, en het toetsvenster begrenst de afspraken. Daarmee zijn enkele processtatussen en overgangen aangetoond. Niet vastgesteld is of de bevoegde medewerker het event ook zelfstandig kan beheren als concept, open, gesloten en gearchiveerd. | [@rbUCSDInstructor; @rbUNLVFaculty] |

: Beoordeling FN-DRO-10 {#tbl:mca-fn-dro-10 column-widths="18,8,50,24"}

## Deelnemerslijsten en export

### FN-EXP-01 – Deelnemerslijst genereren

**Requirement:** Docenten en regisseurs mogen deelnemerlijsten genereren. Deelnemerlijsten kunnen gefilterd worden op event, datum, tijdslot, docent.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een deelnemerslijst kan uit registraties worden samengesteld en gefilterd op evenement, datum, tijdslot en docent. Toegang kan tot bevoegde medewerkers worden beperkt. | [@djangoQueries; @djangoAuth] |
| Academy Attendance | 2–3 | Het afsprakenoverzicht bevat ingeschreven studenten, een zoekveld en sorteerbare kolommen voor naam, datum, tijd en docent, en een exportknop. De kern van het deelnemersoverzicht is aanwezig. Niet alle filters op event, datum, tijdslot en docent en de toegang voor beide medewerkersrollen zijn bevestigd. | [@aaAssessmentOverviewImage; @aaAssessmentVisibility; @aaProductDemo] |
| RegisterBlast | 2–3 | De Professor Portal biedt vóór het examen een overzicht van geregistreerde studenten met datumselectie en sortering op examennaam, tijden en status. De kern van het deelnemersoverzicht is aanwezig; filters op tijdslot en docent bij een gedeeld event zijn niet bevestigd. | [@rbTAMUSAFaculty] |

: Beoordeling FN-EXP-01 {#tbl:mca-fn-exp-01 column-widths="18,8,50,24"}

### FN-EXP-03 – Export of afdrukbare versie ondersteunen

**Requirement:** Er moet een export of afdrukbare versie van de lijst gemaakt kunnen worden.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een geselecteerde deelnemerslijst kan als CSV worden geëxporteerd of in een afdrukbare weergave worden aangeboden. | [@djangoCsv] |
| Academy Attendance | 3 | Het medewerkersoverzicht van alle afspraken toont de ingeschreven studenten bij geplande afspraken en een exportknop. Daarmee is export van het overzicht met inschrijvingen ondersteund. Het werkelijke bestand, de velden en eventuele exportfilters zijn niet ingezien; deze worden afzonderlijk beoordeeld bij FN-EXP-04. | [@aaAssessmentOverviewImage; @aaAssessmentVisibility; @aaExamLogistics] |
| RegisterBlast | 3 | De Texas A&M-handleiding beschrijft dat de History-weergave met studentenregistraties als Excel- of CSV-bestand kan worden geëxporteerd en kan worden afgedrukt. | [@rbTAMUSAFaculty] |

: Beoordeling FN-EXP-03 {#tbl:mca-fn-exp-03 column-widths="18,8,50,24"}

### FN-EXP-04 – Data-export beperken tot het minimum

**Requirement:** De geëxporteerde data moet volledig en functioneel zijn en beperkt blijven tot wat noodzakelijk is voor het beoogde gebruik.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Als export wordt aangeboden, kunnen de geëxporteerde velden expliciet worden geselecteerd op noodzakelijkheid. Autorisatie beperkt wie de export kan uitvoeren. | [@djangoCsv; @djangoAuth; @avg2016] |
| Academy Attendance | ? | Een exportknop en deelnemersnamen zijn zichtbaar in het afsprakenoverzicht, maar het bestand is niet ingezien. Niet vastgesteld is of de uitgevoerde gegevens volledig en beperkt tot noodzakelijke persoonsgegevens zijn. Een vaste export met uitsluitend noodzakelijke gegevens kan ook voldoen; vrije selectie van exportkolommen is geen vereiste. | [@aaAssessmentOverviewImage; @aaExamLogistics; @aaPrivacy2021] |
| RegisterBlast | ? | De History-weergave biedt onder andere naam, datum, examen, status en begin- en eindtijd. De volledige exportvelden en mogelijkheid om deze tot noodzakelijke registratiegegevens te beperken zijn niet vastgesteld. | [@rbTAMUSAFaculty; @rbPrivacy] |

: Beoordeling FN-EXP-04 {#tbl:mca-fn-exp-04 column-widths="18,8,50,24"}

## Context en configuratie

### FN-CON-01 – Koppelen aan programma- en coursecontext

**Requirement:** Events moeten gekoppeld kunnen worden aan een programma, course, klas of andere relevante context.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | LTI kan de coursecontext leveren; een datamodel kan evenementen aan die context koppelen. Voor de beoogde coursegebonden toepassing is hiermee een technisch realiseerbare route beschikbaar. | [@1edtechLtiImplementation; @d2lLtiSecurity; @djangoModels] |
| Academy Attendance | 3 | De productdocumentatie beschrijft activiteiten voor vakken, lessen, groepen en assessmentgroepen. Het demonstratiebeeld van Advanced Ethics toont lessen, alle afspraken en lesinschrijvingen binnen één vakcontext; Radboudumc gebruikt groepen voor relevante onderwijsactiviteiten. Hiermee is koppeling aan een relevante onderwijscontext ondersteund; de daadwerkelijke Brightspace-coursekoppeling wordt apart beoordeeld. | [@aaProductDemo; @aaRegistrations; @aaRadboudCase; @aaAssessmentVisibility] |
| RegisterBlast | 3 | De examenworkflow koppelt afzonderlijke exam submissions aan courses en secties; de course wordt bij Portland State University automatisch vanuit het LMS herkend. Onondaga en Binghamton documenteren koppeling vanuit de geselecteerde Brightspace-course. | [@rbPSUExamSetup; @rbOCCFaculty; @rbBinghamtonFaculty; @rbMinnState] |

: Beoordeling FN-CON-01 {#tbl:mca-fn-con-01 column-widths="18,8,50,24"}

### FN-CON-02 – Evenementen hebben standaardinstellingen

**Requirement:** Een evenement heeft configureerbare standaardinstellingen, zoals slotlengte, capaciteit, annuleringsdeadline en zichtbaarheid.

**Prioriteit:** Could  
**Gewicht:** 12

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Configureerbare standaardwaarden voor slotlengte, capaciteit, deadlines en zichtbaarheid kunnen worden opgeslagen en bij het aanmaken van evenementen worden toegepast. | [@djangoModels; @djangoForms] |
| Academy Attendance | ? | Instellingen voor capaciteit, registratieperiode, doelgroep en zichtbaarheid zijn op het niveau van een inschrijfoptie aangetoond. Niet vastgesteld is of standaardinstellingen op event- of rubriekniveau automatisch gelden voor de onderliggende tijdslots, waaronder slotlengte en annuleringsdeadline. Hergebruik tussen verschillende evenementen wordt afzonderlijk behandeld bij FN-ETM-11. Het handmatig instellen van afzonderlijke opties toont geen overerving van standaardinstellingen. | [@aaRegistrationSettingsImage; @aaRegistrations; @aaAssessmentPlanning; @aaProductDemo] |
| RegisterBlast | 1–3 | De leverancier documenteert dat examens instellingen van een exam group kunnen erven. Hergebruik van instellingen via Clone is aanvullend gedocumenteerd, maar wordt afzonderlijk gewaardeerd bij FN-ETM-11. Overerving van standaardinstellingen is aangetoond; welke standaardwaarden voor slotlengte, capaciteit, annuleringsdeadline en zichtbaarheid automatisch worden toegepast, is niet volledig geverifieerd. | [@rbZoom; @rbPSUExamSetup] |

: Beoordeling FN-CON-02 {#tbl:mca-fn-con-02 column-widths="18,8,50,24"}

### FN-CON-05 – Evenementen beperken tot groepen of selecties

**Requirement:** Medewerkers kunnen de beschikbaarheid van een evenement beperken tot specifieke groupen of selecties studenten binnen een course

**Prioriteit:** Could  
**Gewicht:** 12

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 1–3 | Voor reeds bekende coursegebruikers kan de applicatie een handmatig gekozen selectie vastleggen en toegang server-side beperken. Voor een volledige selectie en automatische groeps- of sectiekoppeling is meer context nodig. Groeps- en sectiedeelnames kunnen via Brightspace-API’s worden opgehaald; een gewone LTI-launch levert niet alle groeps- en sectiedeelnames. Toegang tot de benodigde aanvullende gegevens en permissies binnen de Hanze is niet vastgesteld. | [@d2lGroupsApi; @d2lLtiSecurity] |
| Academy Attendance | 3 | Het formulier toont selectie van toegestane groepen en de omgang met geroosterde groepen. De assessmentworkflow ondersteunt het bepalen van geldige tijdslots per student. Bij Radboudumc worden groepen gebruikt voor de toegang tot onderwijsactiviteiten. De mogelijkheid een groep of selectie te beperken is aangetoond; Brightspace-synchronisatie moet voor Hanze worden bevestigd. | [@aaRegistrationSettingsImage; @aaProductDemo; @aaAssessmentVisibility; @aaRadboudCase] |
| RegisterBlast | 3 | De docent kan een examen beperken tot specifieke studenten via Eligibility & Restrictions. Onondaga gebruikt dit binnen de Brightspace-course; Portland State documenteert zichtbaarheid en inschrijving voor de geselecteerde studenten. Automatische synchronisatie van Brightspace-groepen of -secties is afzonderlijk niet geverifieerd en geen vereiste voor een handmatige selectie. | [@rbOCCFaculty; @rbPSUExamSetup; @rbUCSDInstructor] |

: Beoordeling FN-CON-05 {#tbl:mca-fn-con-05 column-widths="18,8,50,24"}

## Privacy en security

### NF-PS-01 – Dataminimalisatie

**Requirement:** De tool moet alleen data verwerken en opvragen die noodzakelijk is voor het sign-up proces.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | De applicatie kan beperken welke persoonsgegevens zij opvraagt, opslaat en verwerkt. LTI-deploymentinstellingen en het eigen datamodel bieden beheermogelijkheden voor deze gegevensselectie. | [@d2lLtiSecurity; @djangoModels; @avg2016] |
| Academy Attendance | 1–3 | De inschrijfmodule ondersteunt optionele functies en privacyinstellingen zoals het verbergen van namen van andere studenten. Hiermee is enige controle over verwerking en verstrekking van persoonsgegevens aangetoond. De volledige gegevensset, LTI-claims, logging en export voor afspraakinschrijving moeten nog worden beoordeeld. | [@aaPrivacy2021, § 3.1; @aaRegistrations; @aaRegistrationSettingsImage; @aaTrustCentre; @aaD2lIntegration] |
| RegisterBlast | ? | LMS-registratie kan naam en e-mailadres automatisch overnemen. In andere examenconfiguraties worden ook studentnummer, telefoonnummer, geboortedatum, aanpassingen voor toetsafname en examenbestanden verwerkt. Niet vastgesteld is welke velden en processen verplicht zijn dan wel uitgeschakeld kunnen worden in een minimale sign-upconfiguratie. | [@rbTAMUSAFaculty; @rbSouthPlains; @rbWisconsinStudent; @rbPrivacy] |

: Beoordeling NF-PS-01 {#tbl:mca-nf-ps-01 column-widths="18,8,50,24"}

### NF-PS-02 – Alleen eigen registratie zichtbaar

**Requirement:** Student kan registratie/identiteit van andere studenten niet zien.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Server-side autorisatie en filtering op de gebruikersidentiteit kunnen inzage in registraties en identiteiten van andere studenten voorkomen. De eigen implementatie moet op ongeautoriseerde objecttoegang worden getest. | [@djangoAuth; @djangoQueries; @owaspAsvs] |
| Academy Attendance | 3 | De inschrijfconfiguratie toont dat zichtbaarheid van namen van andere ingeschreven studenten en inschrijven namens groepsleden kunnen worden uitgeschakeld. Het getoonde studentenoverzicht bevat alleen de eigen inschrijfstatus en resterende aantallen, zonder namen van andere ingeschreven studenten. De privacyverklaring beschrijft rolgebonden toegang. De score veronderstelt deze privacyvriendelijke instellingen; de werking in alle studentweergaven van de gekozen Hanze-configuratie moet nog worden gevalideerd. | [@aaRegistrationSettingsImage; @aaRegistrationStudentImage; @aaPrivacy2021, § 3.3] |
| RegisterBlast | 2–3 | De student boekt via beschikbare startmomenten en heeft een persoonlijk dashboard met de eigen registratie. De gedocumenteerde individuele workflow ondersteunt de gevraagde privacy grotendeels. Nog niet bevestigd is of bij gedeelde groepsslots en in alle relevante weergaven de identiteit van andere studenten verborgen blijft. | [@rbWisconsinStudent; @rbCompliance] |

: Beoordeling NF-PS-02 {#tbl:mca-nf-ps-02 column-widths="18,8,50,24"}

### NF-PS-03 – De tool registreert geen beoordelingsgegevens

**Requirement:** De gekozen oplossing moet zo kunnen worden ingericht en gebruikt dat voor het registratieproces geen cijfers of beoordelingen worden verzameld, opgeslagen of uitgewisseld.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | De maatwerkoplossing hoeft geen beoordelingsgegevens te modelleren of op te vragen. De LTI-integratie kan zonder Assignment and Grade Services worden ingericht. | [@d2lLtiAdvantage; @djangoModels] |
| Academy Attendance | 2–3 | Inschrijving en feedback zijn afzonderlijke functies; de gedocumenteerde inschrijfworkflow vraagt geen cijfers of beoordelingen als invoer. In oudere privacyinformatie worden ook studieresultaten genoemd. De inschrijfworkflow lijkt zonder beoordelingsfunctionaliteit inzetbaar; of de bedoelde configuratie geen cijfers of resultaten automatisch verwerkt, moet worden bevestigd. | [@aaRegistrations; @aaAssessmentVisibility; @aaD2lIntegration; @aaPrivacy2021, § 3.5] |
| RegisterBlast | 2–3 | De beschreven registratieprocedure vereist geen cijferinvoer; de handleiding van University of Missouri–St. Louis toont dat toetsbestanden optioneel kunnen worden toegevoegd. Verwerking van beoordelingsresultaten is geen aangetoonde noodzakelijke stap voor boeken. Bevestig dat de gekozen inrichting geen resultaten opslaat of via LTI uitwisselt. | [@rbUMSLFaculty; @rbOCCFaculty; @rbUCSDInstructor; @rbTAMUSAFaculty] |

: Beoordeling NF-PS-03 {#tbl:mca-nf-ps-03 column-widths="18,8,50,24"}

### NF-PS-04 – Gegevensstromen documenteren

**Requirement:** De voor het gekozen registratieproces relevante persoonsgegevensstromen moeten voldoende worden gedocumenteerd, waaronder de gegevensuitwisseling tussen Brightspace, de registratieoplossing en eventuele andere betrokken systemen of partijen.

**Prioriteit:** Could  
**Gewicht:** 12

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Gegevensstromen en externe integraties kunnen tijdens het ontwerp en de realisatie worden vastgelegd in technische documentatie. | Eigen technische analyse (documentatieactiviteit) |
| Academy Attendance | 2–3 | Privacyinformatie, integratiedocumentatie en het Trust Centre beschrijven gegevenscategorieën, import en opslag, hosting en externe verwerking op hoofdlijnen. Veel relevante persoonsgegevensstromen kunnen hiermee worden beschreven; de actuele inschrijfmodule en specifieke LTI-configuratie moeten nog worden uitgewerkt. Inzicht in interne softwarecomponenten is niet vereist. | [@aaPrivacy2021; @aaTrustCentre; @aaD2lIntegration] |
| RegisterBlast | 2–3 | Het Trust Center vermeldt een Data Flow Diagram en de praktijkdocumentatie beschrijft doorgifte van gebruikers- en cursusgegevens en registratie-informatie. Dit ondersteunt documentatie van relevante persoonsgegevensstromen. De inhoud van het diagram en de precieze gekozen inrichting zijn nog niet geverifieerd. | [@rbTrustCenter; @rbMinnState; @rbOCCFaculty; @rbTAMUSAFaculty] |

: Beoordeling NF-PS-04 {#tbl:mca-nf-ps-04 column-widths="18,8,50,24"}

### NF-PS-07 – Security by design

**Requirement:** De Sign-Up Tool moet worden ontworpen volgens het security-by-designprincipe.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een veilig ontwikkelproces kan gebruikmaken van bestaande beveiligingsmaatregelen en een verificatiestandaard zoals OWASP ASVS. De naleving moet tijdens realisatie worden getoetst; deze beoordeling bewijst nog geen veiligheid. | [@djangoSecurity; @owaspAsvs] |
| Academy Attendance | 3 | Visma vermeldt Academy Attendance als aangesloten op het Visma Cloud Delivery Model en vermeldt certificering/assurance bij de leverancier. Het deliverymodel beschrijft geïntegreerde engineering- en beveiligingsmaatregelen en externe audits. Daarmee is een gedocumenteerde aanpak voor veilig ontwikkelen en beheren aanwezig; scope en daadwerkelijke toepassing moeten bij afname worden gecontroleerd. | [@aaTrustCentre; @vismaCloudDelivery] |
| RegisterBlast | 3 | Het Trust Center vermeldt beveiligingsmaatregelen zoals secure-developmenttraining, penetratietesten, wijzigingsbeheer en een SOC 2 Type 2-rapport. Dit ondersteunt een gedocumenteerde aanpak voor veilig ontwikkelen en beheren; de onderliggende rapporten en exacte scope zijn niet ingezien. | [@rbTrustCenter; @rbAdminVPAT] |

: Beoordeling NF-PS-07 {#tbl:mca-nf-ps-07 column-widths="18,8,50,24"}

### NF-PS-08 – Least privilege

**Requirement:** De tool geeft gebruikers alleen permissies die nodig zijn voor het uitvoeren van hun rol en taak.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Applicatierollen, server-side controles en beperkte integratiepermissies kunnen de toegangsrechten beperken tot wat nodig is voor de rol of taak. | [@djangoAuth; @d2lLtiSecurity; @owaspAsvs] |
| Academy Attendance | 2–3 | Rolgebonden toegang, afzonderlijke weergaven en beperkingen op inschrijfdoelgroepen en inzage zijn gedocumenteerd. Daarmee is een groot deel van het beperken van toegangsrechten aantoonbaar ondersteund. Fijnmazige rechten voor alle acties van de beoogde afspraakworkflow moeten nog worden gevalideerd. | [@aaPrivacy2021, § 3.3; @aaD2lIntegration; @aaRegistrationSettingsImage; @aaProductDemo] |
| RegisterBlast | 2–3 | Het product onderscheidt studenten, docenten en beheerders en ondersteunt restricties op toegestane studenten. Het Trust Center beschrijft toegangscontrole en least privilege. Exacte rechten op events, studentgegevens en beheeracties in de gekozen configuratie zijn niet volledig geverifieerd. | [@rbTrustCenter; @rbAdminVPAT; @rbUCSDInstructor] |

: Beoordeling NF-PS-08 {#tbl:mca-nf-ps-08 column-widths="18,8,50,24"}

### NF-PS-09 – Bewaar- en verwijderingsregels voor gegevens

**Requirement:** De Sign-Up Tool moet vastleggen hoelang registratiegegevens worden bewaard en wanneer ze worden verwijderd of gearchiveerd.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Bewaartermijnen kunnen worden vastgelegd en periodieke verwijdering of archivering kan met applicatietaken worden gerealiseerd. De Hanze moet de toepasselijke termijnen nog bepalen. | [@djangoManagementCommands; @djangoQueries; @avg2016] |
| Academy Attendance | 1–3 | Voor aanwezigheidsgegevens is een met de instelling overeengekomen bewaartermijn beschreven, gevolgd door mogelijke anonimisering. Daarmee is beleid voor bewaring en anonimisering in het product gedeeltelijk aangetoond. De actuele regels voor inschrijvingen moeten worden bevestigd; uitvoering door de leverancier kan voldoen. | [@aaPrivacy2021, § 3.2 en § 5.3; @aaTrustCentre] |
| RegisterBlast | 2–3 | De GDPR-FAQ beschrijft bewaarbeleid en verwijdering op aanwijzing van een instelling of persoon; de privacyverklaring geeft algemene doelgebonden bewaaregels. Hiermee zijn bewaarbeleid en de mogelijkheid om regels af te spreken grotendeels onderbouwd. Exacte termijnen en uitvoering voor de gekozen registratieconfiguratie blijven open. | [@rbCompliance; @rbPrivacy; @rbTrustCenter] |

: Beoordeling NF-PS-09 {#tbl:mca-nf-ps-09 column-widths="18,8,50,24"}

## Onderhoudbaarheid

### NF-MA-01 – Onderhoudbare en breed gedragen technologie

**Requirement:** Voor een zelfbouwoplossing moet gebruik worden gemaakt van breed gedragen technologieën. Voor een SaaS-oplossing moet de leverancier het technische onderhoud en de continuïteit van de oplossing waarborgen.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Ondersteunde, gedocumenteerde open technologieën met onderhoudsbeleid zijn beschikbaar, bijvoorbeeld Django en PostgreSQL. De uiteindelijke technologiekeuze en aansluiting bij beschikbare kennis moeten nog worden beoordeeld. | [@djangoReleasePolicy; @postgresqlVersionPolicy]; interviews BII (ca. 6–8 min), TKI (ca. 7–9 min) en HI (ca. 3–6 min) |
| Academy Attendance | 3 | De leverancier onderhoudt en ondersteunt de SaaS-oplossing en beschrijft generieke doorontwikkeling en een supportproces. Xedule meldt dat Academy Attendance na de aangekondigde fusie per 1 januari 2027 wordt voortgezet. Contractuele continuïteits- en serviceafspraken moeten nog worden gecontroleerd. | [@aaProductAbout; @aaSupport; @aaXeduleMerger; @aaTrustCentre] |
| RegisterBlast | 3 | RegisterBlast biedt Exam Scheduling als beheerde SaaS-oplossing met productondersteuning. Het eigen Trust Center vermeldt continuiteits-, herstel- en backupmaatregelen. De specifieke serviceafspraken moeten contractueel worden gecontroleerd. | [@rbExams; @rbTrustCenter; @rbMinnState] |

: Beoordeling NF-MA-01 {#tbl:mca-nf-ma-01 column-widths="18,8,50,24"}

### NF-MA-05 – Codereviews en kwaliteitsborging

**Requirement:** Het ontwikkelproces moet codereviews en kwaliteitscontroles faciliteren voordat de applicatie in productie gaat. Voor een Saas-oplossing ligt de verantwoording voor de kwaliteit bij de leverancier.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Versiebeheer, pull-requestreviews en geautomatiseerde tests kunnen worden ingezet om codereviews en kwaliteitscontrole te faciliteren. Het daadwerkelijke proces moet nog worden ingericht. | [@githubCodeReview; @djangoTesting] |
| Academy Attendance | 3 | Bij SaaS ligt kwaliteitsborging bij de leverancier. Academy Attendance valt volgens het Trust Centre onder het Visma Cloud Delivery Model. Dit model vereist engineering- en operationele maatregelen en wordt extern getoetst. De concrete codereviewprocedure voor dit product is niet openbaar; dit is geen expliciete Hanze-verplichting voor SaaS. | [@aaTrustCentre; @vismaCloudDelivery] |
| RegisterBlast | 3 | De leverancier draagt verantwoordelijkheid voor kwaliteitsborging. Het toegankelijkheidsrapport van het beheerdersportaal van juli 2026 beschrijft interne codebeoordeling en handmatige en geautomatiseerde toegankelijkheidstests. Het Trust Center vermeldt wijzigingsbeheer en beveiligingstesten. Daarmee zijn concrete kwaliteitsactiviteiten gedocumenteerd. | [@rbAdminVPAT; @rbTrustCenter] |

: Beoordeling NF-MA-05 {#tbl:mca-nf-ma-05 column-widths="18,8,50,24"}

### NF-MA-07 – Interne ontwikkelbaarheid en doorontwikkeling

**Requirement:** De oplossing moet bij voorkeur door de Hanze zelfstandig kunnen worden aangepast en doorontwikkeld, zonder voor iedere functionele wijziging afhankelijk te zijn van de oorspronkelijke leverancier.

**Prioriteit:** Should  
**Gewicht:** 20

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 1–3 | De maatwerkoplossing kan configureerbare functionaliteit bieden en met breed gedragen, aanpasbare technologie worden gebouwd. Onafhankelijke functionele uitbreiding is technisch haalbaar als de Hanze toegang en wijzigingsrechten op de broncode krijgt. De beschikbaarheid van deze rechten en interne ontwikkelcapaciteit is nog niet vastgesteld. De ondergrens betreft de haalbaarheid van eigen configuratie, niet een bevestiging van eigenaarschap of beschikbare ontwikkelaars. | Interview BII (ca. 2, 4, 31–33 en 38–40 min); eigen technische analyse |
| Academy Attendance | 1 | In de onderzochte SaaS-inrichting biedt de leverancier configureerbare standaardsoftware en ontwikkelt deze generiek door op basis van klantwensen. De Hanze kan daarmee configuratieaanpassingen uitvoeren; voor uitbreiding buiten deze configuratie is de gedocumenteerde aanpak afhankelijk van de leverancier. De score betreft de standaarddienst, niet een uitspraak over eventuele maatwerkafspraken buiten deze dienst. | [@aaSupport]; interview AA (10:49–11:18) |
| RegisterBlast | 1 | In de onderzochte beheerde Exam Scheduling-dienst kunnen medewerkers examenaanvragen, exam groups en instellingen aanpassen. De leverancier beheert de software; de gedocumenteerde onafhankelijke aanpassingsmogelijkheden binnen deze standaarddienst blijven beperkt tot configuratie. De score betreft die inrichting, niet een uitspraak over eventuele aanvullende API- of maatwerkafspraken. | [@rbPSUExamSetup; @rbZoom; @rbExams] |

: Beoordeling NF-MA-07 {#tbl:mca-nf-ma-07 column-widths="18,8,50,24"}

## Integratie

### NF-INT-01 – Sign-Up Tool toegankelijk vanuit Brightspace

**Requirement:** De Sign-Up Tool moet toegankelijk zijn vanuit de relevante Brightspace content.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Brightspace biedt mogelijkheden om een geregistreerde en uitgerolde externe LTI-tool in coursecontent beschikbaar te stellen. Toegang tot de benodigde deployment moet tijdens realisatie worden geregeld. | [@d2lLtiAdvantage] |
| Academy Attendance | 3 | De D2L IntegrationHub vermeldt Academy Attendance als externe Brightspace-integratie via LTI 1.3. De leverancier beschrijft LMS-integratie. In het Hanze-interview is bevestigd dat de koppeling toen nog niet was ingericht. Beschikbaarstelling in de juiste course vereist deployment. | [@aaD2lIntegration; @d2lLtiAdvantage]; interview AA (11:29–11:38) |
| RegisterBlast | 3 | Minnesota State documenteert toevoeging van RegisterBlast als externe leertool aan Brightspace-coursecontent. Onondaga en Binghamton tonen daadwerkelijk toegang voor docenten en studenten vanuit Brightspace in de examenworkflow. | [@rbMinnState; @rbOCCFaculty; @rbBinghamtonFaculty; @rbBinghamtonStudents] |

: Beoordeling NF-INT-01 {#tbl:mca-nf-int-01 column-widths="18,8,50,24"}

### NF-INT-02 – Gebruik het Brightspace-integratiemechanisme

**Requirement:** De oplossing ondersteunt een Brightspace-integratiemechanisme om de geauthenticeerde gebruiker en coursecontext veilig op te halen. Indien toepasbaar wordt LTI 1.3/LTI Advantage gebruikt.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | LTI 1.3/LTI Advantage is een gedocumenteerd Brightspace-integratiemechanisme waarmee de geauthenticeerde gebruikers- en coursecontext veilig kan worden opgehaald. Het Brightspace-interview ondersteunt deze route. Goedkeuring en deployment binnen Hanze worden afzonderlijk gecontroleerd. | interview BI (ca. 10–14 en 19–20 min); [@1edtechLtiImplementation; @d2lLtiAdvantage] |
| Academy Attendance | 3 | D2L vermeldt LTI 1.3 voor Academy Attendance. Het ondersteunde integratiemechanisme is aangetoond; de Hanze-koppeling was ten tijde van het interview nog niet ingericht. Goedkeuring, deployment en concrete verwerking van coursecontext worden afzonderlijk gevalideerd. | [@aaD2lIntegration]; interview AA (11:29–11:38) |
| RegisterBlast | 3 | RegisterBlast vermeldt LTI 1.3-ondersteuning; Minnesota State documenteert toegang via Brightspace en rostersynchronisatie. Hiermee is ondersteuning van het gewenste integratiemechanisme aangetoond. Hanze-goedkeuring en deployment zijn afzonderlijke voorwaarden. | [@rbTestingFeatures; @rbMinnState; @rbOCCFaculty] |

: Beoordeling NF-INT-02 {#tbl:mca-nf-int-02 column-widths="18,8,50,24"}

## Authenticatie en autorisatie

### NF-AUT-01 – De Sign-Up Tool gebruikt SSO

**Requirement:** De tool moet gebruikmaken van de beschikbare SSO binnen de Hanze. Als de tool vanuit een geauthenticeerde Hanzeomgeving wordt gebruikt, moet deze context worden hergebruikt.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | LTI 1.3 kan de geauthenticeerde gebruikerscontext uit Brightspace hergebruiken. De tool moet de launch veilig valideren en zelf een applicatiesessie opzetten. | [@1edtechLtiImplementation; @d2lLtiSecurity] |
| Academy Attendance | 3 | SAML-SSO is als integratiemogelijkheid gedocumenteerd. Tijdens het Academy Attendance-interview is met het Hanze-account en tweefactorauthenticatie succesvol ingelogd op de testopleiding. De hergebruikte Brightspace-gebruikerscontext via LTI moet nog bij de concrete integratie worden gevalideerd. | [@aaD2lIntegration; @aaPrivacy2021, § 3.1]; interview AA (17:59–20:19) |
| RegisterBlast | 3 | Minnesota State documenteert single sign-on via een LTI-link in Brightspace; Onondaga en Binghamton gebruiken de coursegebonden examenworkflow. De concrete functionaliteit om een bestaande LMS-identiteit te gebruiken is dus productmatig aangetoond; Hanze-deployment blijft afzonderlijk te verifiëren. | [@rbMinnState; @rbOCCFaculty; @rbBinghamtonFaculty; @rbTAMUSAFaculty] |

: Beoordeling NF-AUT-01 {#tbl:mca-nf-aut-01 column-widths="18,8,50,24"}

### NF-AUT-02 – Ondersteuning van RBAC

**Requirement:** De tool ondersteunt role-based access control (RBAC) voor gebruikers.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | LTI-contextrollen kunnen worden gekoppeld aan applicatierollen en actiespecifieke autorisatie. De precieze mapping en controles moeten worden ontworpen en getest. | [@1edtechLtiImplementation; @djangoAuth] |
| Academy Attendance | 3 | De privacyverklaring beschrijft afzonderlijke rollen met verschillend toegangsbereik; het product biedt gepersonaliseerde overzichten voor studenten, docenten en administratie. Het gesprek illustreert dat de rechten van de testgebruiker beperkt waren. Exacte Hanze-rolmapping blijft een configuratievraag. | [@aaPrivacy2021, § 2.4 en § 3.3; @aaD2lIntegration]; interview AA (20:08–21:19) |
| RegisterBlast | 3 | RegisterBlast onderscheidt studentenportal en Professor Portal voor docenten met examenbeheer, en het afzonderlijke beheerdersportaal. Praktijkdocumentatie toont verschillende handelingen voor studenten en medewerkers; de precieze Hanze-rolmapping en minimale machtigingen zijn afzonderlijke configuratievragen. | [@rbAdminVPAT; @rbStudentVPAT; @rbOCCFaculty; @rbUCSDInstructor] |

: Beoordeling NF-AUT-02 {#tbl:mca-nf-aut-02 column-widths="18,8,50,24"}

## Betrouwbaarheid en data-integriteit

### NF-BDI-01 – De tool moet overweg kunnen met gelijktijdig gebruik

**Requirement:** Twee gelijktijdige acties mogen capaciteit niet overschrijden en een mislukte transactie mag geen gedeeltelijke toestand achterlaten.

**Prioriteit:** Must  

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Databasetransacties en locking maken het mogelijk capaciteit atomair te controleren en registratiehandelingen uit te voeren. Constraints kunnen aanvullende consistentie bewaken. Gelijktijdigheid en foutafhandeling moeten worden getest. | [@djangoTransactions; @postgresqlLocking; @postgresqlConstraints] |
| Academy Attendance | ? | Inschrijvingen en bezetting worden realtime verwerkt. Dit maakt de werking bij gelijktijdige inschrijvingen aannemelijk, maar bewijst niet dat de laatste plek maximaal eenmaal kan worden toegewezen of dat een mislukte actie geen inconsistente toestand achterlaat. Een verklaring van de leverancier of een gerichte praktijktest kan dit bevestigen; interne implementatiedetails zijn niet vereist. | [@aaAssessmentVisibility; @aaD2lIntegration] |
| RegisterBlast | ? | Het product ondersteunt beschikbaarheid en sluiting bij het bereiken van de capaciteit. De bronnen bevestigen niet het gedrag bij twee gelijktijdige boekingen voor de laatste plek of een onderbroken registratie. Een verklaring van de leverancier of gerichte praktijktest volstaat; interne databasearchitectuur is niet vereist. | [@rbSouthPlains; @rbTrustCenter] |

: Beoordeling NF-BDI-01 {#tbl:mca-nf-bdi-01 column-widths="18,8,50,24"}

### NF-BDI-02 – Technische monitoring en logging

**Requirement:** De oplossing moet technische monitoring en logging ondersteunen. De werking en beschikbaarheid van de applicatie kan gemonitord worden en technische fouten kunnen worden onderzocht.

**Prioriteit:** Should  
**Gewicht:** 20

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een webapplicatie kan technische fouten loggen en meetwaarden beschikbaar stellen voor monitoring van de werking en beschikbaarheid, bijvoorbeeld met Prometheus. | [@djangoLogging; @prometheusOverview] |
| Academy Attendance | 1–3 | Het Visma Cloud Delivery Model en het Visma Security Program documenteren operationele processen, beveiligingsmonitoring en incidentrespons voor aangesloten diensten. Dit is gedeeltelijk bewijs van technische monitoring en incidentonderzoek. Specifieke bewaking van beschikbaarheid en logging van applicatiefouten in afspraakinschrijvingen moet nog worden bevestigd; monitoring door de leverancier kan voldoen. | [@aaTrustCentre; @vismaCloudDelivery; @vismaSecurityProgram] |
| RegisterBlast | 1–3 | Het Trust Center vermeldt beschikbaarheidsmonitoring, auditlogging en toegangslogbeheer; de openbare statuspagina geeft inzicht in beschikbaarheid. Daarmee is technische beschikbaarheidsmonitoring aangetoond. Of technische applicatiefouten voor de beoogde registratieflow gelogd en onderzocht kunnen worden, is niet expliciet vastgesteld. | [@rbTrustCenter; @rbStatus] |

: Beoordeling NF-BDI-02 {#tbl:mca-nf-bdi-02 column-widths="18,8,50,24"}

### NF-BDI-03 – Audittrail van gebruikershandelingen

**Requirement:** De tool registreert aanmeldingen en administratieve wijzigingen, waaronder de actor, de actie en het tijdstip, zodat deze acties kunnen worden gecontroleerd. Hierbij moet minimaal worden vastgelegd welke handeling is uitgevoerd, door wie, op welk onderdeel en op welk tijdstip.

**Prioriteit:** Should  
**Gewicht:** 16

| Oplossing | Score | Onderbouwing | Bron |
|---|:---:|---|---|
| Maatwerk | 3 | Een afzonderlijke auditregistratie kan per relevante handeling de actor, actie, het betrokken object en tijdstip opslaan. De audittrail vereist eigen implementatie en toegangs- en bewaarbeleid. | [@djangoModels] |
| Academy Attendance | ? | De privacyverklaring beschrijft incheckgegevens en de demonstratie toont inschrijfhistorie en aanwezigheidsregistratie. Dat betekent niet dat inschrijven, wijzigen, annuleren en administratieve aanpassingen als auditgebeurtenissen worden vastgelegd met actor, actie, object en tijdstip. Geen productgerichte documentatie gevonden die dit voor de inschrijfworkflow bevestigt. Een zichtbaar inschrijfoverzicht is niet hetzelfde als een audittrail van handelingen. | [@aaPrivacy2021, § 3.1; @aaProductDemo; @aaAttendanceReporting] |
| RegisterBlast | ? | Het Trust Center noemt Audit Logging en Access Log Management. Niet aangetoond is dat de relevante businesshandelingen, zoals registreren, wijzigen en administratief verwijderen, worden vastgelegd met actor, actie, object en tijdstip. De algemene vermelding van auditlogging bewijst geen registratie van de gevraagde businesshandelingen. | [@rbTrustCenter] |

: Beoordeling NF-BDI-03 {#tbl:mca-nf-bdi-03 column-widths="18,8,50,24"}

## Productievoorwaarden

Deze voorwaarden maken geen onderdeel uit van de gewogen vergelijking. Per oplossing wordt beoordeeld of redelijkerwijs aan de voorwaarden kan worden voldaan voordat de oplossing in productie wordt genomen. Dit betekent niet dat de benodigde goedkeuringen en overeenkomsten al zijn verkregen.

**Requirement NF-PS-05:** Het project moet een privacyquickscan uitvoeren.

**Requirement NF-PS-06:** Als een externe partij persoonsgegevens verwerkt, moet er een verwerkingsovereenkomst worden opgesteld.

**Requirement NF-MA-02:** Voordat de oplossing operationeel wordt, is duidelijk waar het eigenaarschap en het onderhoud van de applicatie ligt.

| Productievoorwaarde | Maatwerk | Academy Attendance | RegisterBlast |
|---|---|---|---|
| NF-PS-05 – Privacyquickscan | Nog te beoordelen | Bestaande productinzet bij Hanze is bekend. Hosting, verwerkers en beveiligingskader zijn gedocumenteerd; de quickscan voor de nieuwe module en gegevensstromen moet nog worden uitgevoerd of de bestaande toetsing worden herbevestigd. [@aaTrustCentre]; interview AA (2:28–5:18, 7:21–8:17) | Het Trust Center vermeldt beveiligingsrapporten en subverwerkers. De privacyquickscan moet de specifieke module, gegevensstromen, hostingregio, eventuele internationale doorgifte en verwerkers toetsen. [@rbTrustCenter; @rbPrivacy] |
| NF-PS-06 – Verwerkersovereenkomst (indien van toepassing) | Nog te beoordelen | Leverancier treedt volgens de privacyverklaring als verwerker op. Toepasselijkheid en reikwijdte van de bestaande of nieuwe verwerkersovereenkomst voor inschrijvingen, hosting en subverwerkers moeten worden bevestigd. [@aaPrivacy2021; @aaTrustCentre] | De algemene privacyverklaring vermeldt dat overeenkomsten met instellingen voorgaan. Een toepasselijke verwerkersovereenkomst en actuele subverwerkerslijst zijn niet ingezien. [@rbPrivacy; @rbTrustCenter] |
| NF-MA-02 – Eigenaarschap en onderhoud | Nog te beoordelen | Functioneel beheer voor de huidige aanwezigheidsmodule is aanwezig; technisch onderhoud ligt bij de leverancier. Eigenaarschap, functioneel beheer, licentie en support voor de inschrijfmodule en Brightspace-koppeling moeten nog worden belegd. [@aaSupport; @aaXeduleMerger]; interview AA (2:28–5:18, 11:29–11:38, 22:39–23:23) | De leverancier verzorgt de SaaS-dienst en support. Hanze moet eigenaarschap, functioneel beheer, licentie, supportafspraken en de Brightspace-integratie beleggen. [@rbMinnState; @rbTrustCenter] |
| Goedkeuring Brightspace-integratie (NF-INT-02) | LTI-deployment, permissies en beveiligingstoets afstemmen met de Hanze. | Beoogde LTI-deployment en daarbij beschikbare claims, koppelingen en rechten lokaal afstemmen. | LTI-deployment, rostersynchronisatie, gegevensuitwisseling en rechten lokaal afstemmen. |

: Beoordeling productievoorwaarden {#tbl:mca-productievoorwaarden column-widths="20,14,33,33"}

## Maatwerkspecifieke requirement en projectvoorwaarde

**Requirement NF-MA-04:** Voor een maatwerkoplossing moet de architectuur de presentatie-, integratie- en dataverantwoordelijkheden scheiden.

**Requirement NF-MA-06:** Belangrijke technische keuzes voor de implementatie en integratie van de gekozen oplossing moeten worden gedocumenteerd en onderbouwd.

| Voorwaarde | Toepassing | Onderbouwing |
|---|---|---|
| NF-MA-04 – Scheiding van presentatie, integratie en data | Alleen maatwerk; ontwerp- en realisatievoorwaarde | BII (ca. 11–12 min) bespreekt gelaagde softwarearchitectuur voor eigen ontwikkeling. Het Hanze-architectuurkader §2.5 vereist gedocumenteerde integraties en gegevensbeheer, niet een specifieke interne architectuur van een SaaS-product. [@hanze2026applicatiekader, pp. 9-10] |
| NF-MA-06 – Technische keuzes documenteren | Alle alternatieven; algemene projectvoorwaarde | Grote technische keuzes voor de implementatie en integratie van de geselecteerde oplossing worden gedocumenteerd en gemotiveerd. Voor maatwerk omvat dit ook eigen ontwerpkeuzes; voor SaaS niet de motivering van interne ontwerpkeuzes van de leverancier. BII (ca. 6–8 min). |

: Afzonderlijk beoordeelde voorwaarden {#tbl:mca-aanvullende-voorwaarden column-widths="27,21,52"}
