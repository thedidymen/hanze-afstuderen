# Vergelijken van oplossingen

## Inleiding

In het voorgaande hoofdstuk zijn verschillende oplossingen voor de Sign-Up Tool onderzocht. Op basis van de initiële toetsing aan de Must-requirements zijn drie oplossingen geselecteerd voor verder onderzoek: Academy Attendance, RegisterBlast en een maatwerkoplossing.

In dit hoofdstuk worden de drie oplossingen in meer detail vergeleken. Waar eerder een brede selectie van mogelijke oplossingen is onderzocht, worden de geselecteerde oplossingen nu beoordeeld aan de hand van de relevante requirements. Het doel van de vergelijking is om de sterke kanten, beperkingen en onzekerheden in kaart te brengen en tot een onderbouwde voorkeursoplossing te komen.

## Criteria voor de vergelijking

De requirements uit het requirementhoofdstuk vormen de primaire basis voor het vergelijken van de oplossingen. Hiermee blijft de uiteindelijke keuze herleidbaar tot de behoeften van de stakeholders.

De Must-requirements vormen het minimum waaraan een oplossing moet voldoen. De beoordeling geeft inzicht in de mate waarin een oplossing een requirement ondersteunt. Bij gedeeltelijke ondersteuning of onvoldoende bewijs blijft het onzeker of aan de volledige requirement kan worden voldaan. Een oplossing die aantoonbaar niet aan een Must-requirement kan voldoen, valt af als geschikte eindoplossing.

Voor de Should- en Could-requirements worden de beoordelingsscores gecombineerd met de eerder vastgestelde requirementprioriteiten. Hiermee ontstaat per oplossing een gewogen totaalscore. Requirements met een hogere prioriteit hebben hierdoor een grotere invloed op de totaalscore. Won't-requirements vallen buiten de scope van het project.

De maatwerkspecifieke requirements en productievoorwaarden worden afzonderlijk van de MCA behandeld.

De analyse maakt onderscheid tussen de mate waarin functionaliteit wordt ondersteund en de beschikbaarheid van bewijs daarvoor. De beoordeling is waar mogelijk gebaseerd op leveranciersdocumentatie, technische documentatie, interviews en informatie over de bestaande Hanzeomgeving. Functionaliteit waarvoor onvoldoende bewijs beschikbaar is, wordt als niet geverifieerd beschouwd. Alleen wanneer uit de beschikbare informatie blijkt dat functionaliteit niet wordt ondersteund, wordt deze als niet ondersteund beoordeeld.

De beoordeling van de maatwerkoplossing vereist een andere interpretatie dan die van bestaande producten. Academy Attendance en RegisterBlast worden beoordeeld op aantoonbaar beschikbare functionaliteit. Bij de maatwerkoplossing wordt beoordeeld of het technisch haalbaar is om een requirement te realiseren. De oplossing bestaat nog niet als operationeel product. Technische haalbaarheid betekent daarom niet dat de functionaliteit al is gerealiseerd of gevalideerd.

De productievoorwaarden die in het requirementhoofdstuk zijn vastgesteld, worden afzonderlijk beoordeeld. Hierbij wordt onderzocht of voor elk van de oplossingen redelijkerwijs aan deze voorwaarden kan worden voldaan.

## Multicriteria-analyse

Een multicriteria-analyse (MCA) wordt gebruikt om de drie oplossingen systematisch te vergelijken. Deze MCA is gebaseerd op gevestigde Multi-Criteria Decision Analysis (MCDA)-methoden, waarbij alternatieven worden beoordeeld aan de hand van een vooraf vastgestelde verzameling criteria [@belton2002mcda; @dodgson2009mca].

De requirements vormen de criteria voor de vergelijking. Must-requirements worden als harde voorwaarden behandeld, terwijl Should- en Could-requirements onderdeel zijn van de gewogen vergelijking. Dit maakt de beoordeling transparant en inzichtelijk op welke criteria de oplossingen van elkaar verschillen.

Voor de gewogen vergelijking wordt een lineair additief model gebruikt, waarbij de beoordelingsscore per criterium wordt vermenigvuldigd met het bijbehorende gewicht en de gewogen scores worden opgeteld tot een totaalscore. De beoordelingsschaal en berekeningswijze worden voorafgaand aan de beoordeling vastgesteld. Daarnaast worden de criteria gecontroleerd op overlap, zodat dezelfde functionaliteit niet onbedoeld meerdere keren wordt meegewogen.

Naast de vergelijking op basis van requirements worden ook praktische en organisatorische verschillen tussen de oplossingen meegenomen in het uiteindelijke oordeel. Hierbij gaat het onder andere om implementatie-inspanning, benodigde integraties, technisch onderhoud, functioneel beheer en eigenaarschap op de lange termijn. Voor zover deze aspecten al door requirements worden afgedekt, worden ze niet opnieuw als afzonderlijk criterium meegewogen. De overige praktische en organisatorische aspecten worden aanvullend kwalitatief beoordeeld.

### Beoordelinsschaal

Elk requirement wordt beoordeeld op een vierpuntsschaal. De score geeft aan in welke mate de oplossing het requirement ondersteunt. Bij onvoldoende bewijs om een requirement te beoordelen, wordt deze gemarkeerd als Niet geverifieerd en krijgt deze geen numerieke score. De gehanteerde beoordelingsschaal is weergegeven in @tbl:mca-beoordelingsschaal.  

| Score | Beoordeling      | Betekenis |
|:-----:|------------------|-----------|
| 3     | Volledig         | De volledige requirement wordt ondersteund. |
| 2     | Grotendeels      | De requirement wordt grotendeels ondersteund, met beperkte functionele tekortkomingen. |
| 1     | Gedeeltelijk     | Slechts een beperkt deel van de requirement wordt ondersteund. |
| 0     | Niet ondersteund | De requirement wordt aantoonbaar niet ondersteund. |
| ?     | Niet geverifieerd | Onvoldoende bewijs voor een beoordeling. |
| 2–3 | Grotendeels geverifieerd | Het grootste deel is aangetoond, volledige ondersteuning is nog onzeker. |
| 1–3 | Gedeeltelijk geverifieerd | Een deel is aangetoond, volledige ondersteuning is nog onzeker. |

: Beoordelingsschaal voor de Multi-Criteria Analyse {#tbl:mca-beoordelingsschaal}

### Weging en berekening

De prioriteitsscores uit het requirementhoofdstuk worden gebruikt als gewichten voor de Should- en Could-requirements. De gewogen totaalscore voor elk alternatief wordt berekend door iedere beoordelingsscore te vermenigvuldigen met het bijbehorende gewicht en de resultaten op te tellen. De totaalscore wordt uitgedrukt als percentage van de maximaal haalbare score, volgens @eq:mca-totaalscore. De gebruikte symbolen en variabelen worden toegelicht in @tbl:mca-symbolen.

$$
V(a) = \frac{\sum_{i=1}^{n} w_i \cdot s_i(a)}
{3 \cdot \sum_{i=1}^{n} w_i} \times 100
$$ {#eq:mca-totaalscore}

| Symbool  | Betekenis |
|----------|-----------|
| $V(a)$   | Gewogen totaalscore van alternatief $a$, uitgedrukt als percentage |
| $w_i$    | Prioriteitsscore van criterium $i$ |
| $s_i(a)$ | Beoordelingsscore voor alternatief $a$ op criterium $i$ |
| $n$      | Aantal gewogen criteria |
| $3$      | Maximaal haalbare beoordelingsscore |

: Symbolen en variabelen van het gewogen scoringsmodel {#tbl:mca-symbolen}

### Overlap tussen criteria

Voordat de verschillende oplossingen worden beoordeeld, worden de requirements gecontroleerd op overlap. Requirements die dezelfde onderliggende functionaliteit beschrijven, worden samengevoegd tot één beoordelingscriterium. Hiermee wordt voorkomen dat dezelfde functionaliteit dubbel wordt meegewogen. De hoogste oorspronkelijke prioriteitsscore wordt gebruikt als gewicht voor het samengestelde criterium.

Bij deze controle is één overlap vastgesteld. FN-ETM-08 beschrijft het configureren van een annuleringsdeadline, terwijl FN-SR-02 de handhaving ervan beschrijft. Beide requirements dragen bij aan dezelfde onderliggende functionaliteit en worden daarom als één criterium beoordeeld. De oorspronkelijke requirements blijven ongewijzigd; de samenvoeging geldt uitsluitend voor de MCA. Het samengestelde beoordelingscriterium en het bijbehorende gewicht zijn weergegeven in @tbl:mca-samengevoegde-criteria.

| Requirements | Samengesteld criterium | Gewicht |
|---|---|---:|
| FN-ETM-08, FN-SR-02 | Configureerbare en gehandhaafde annuleringsdeadline | 16 |

: Samengevoegde beoordelingscriteria {#tbl:mca-samengevoegde-criteria}

Na samenvoeging en het uitsluiten van productievoorwaarden en maatwerkspecifieke requirements blijven er 20 gewogen beoordelingscriteria over, met een gezamenlijk gewicht van 305. De 25 Must-requirements worden afzonderlijk beoordeeld.

### Omgaan met onzekerheden

Bij onvoldoende bewijs krijgt een requirement de status `Niet geverifieerd`. Wanneer gedeeltelijke ondersteuning is aangetoond, wordt een deelinterval gebruikt. Dit interval geeft de laagst onderbouwde en de hoogst mogelijk score weer. 

Het uitsluiten van deze criteria uit de berekening zou betekenen dat de vergelijking voor iedere oplossing andere criteria hanteert.Om dit te voorkomen, hanteert de MCA een onder- en bovengrens per oplossing. De ondergrens gaat uit van de laagst mogelijke score voor alle niet-geverifieerde criteria en de bovengrens van de hoogst mogelijke score. De reeds vastgestelde scores blijven hierbij ongewijzigd. Deze grenzen geven de bandbreedte van mogelijke uitkomsten weer, in plaats van één definitieve totaalscore.

Aanvullend onderzoek richt zich op onzekerheden die de oplossingskeuze kunnen beïnvloeden. Het onderzoek documenteert de resterende onzekerheden als beperkingen.

De berekening van de onder- en bovengrens geldt uitsluitend voor de Should- en Could-criteria. Bij Must-requirements geven deelintervallen inzicht in de aangetoonde ondersteuning, maar blijft volledige ondersteuning een harde voorwaarde. Niet volledig geverifieerde Must-requirements vereisen afzonderlijke beoordeling voordat een oplossing als geschikt kan worden beschouwd.

## Beoordeling van de oplossingen

De drie oplossingen zijn afzonderlijk beoordeeld aan de hand van de criteria. Per criterium zijn de beoordelingsscore, onderbouwing en gebruikte bronnen vastgelegd in de @sec:mca. Wanneer functionaliteit niet volledig kon worden geverifieerd, zijn de resterende onzekerheden gedocumenteerd.

### Academy Attendance

Voor de beoordeling van Academy Attendance is gebruikgemaakt van productdocumentatie, demonstraties en een interview (zie @sec:aa) met de functioneel beheerder van Academy Attendance bij de Hanze. De beoordeling richt zich op de mate waarin de beschikbare functionaliteit de beoogde workflow ondersteunt, inclusief afhankelijkheden van aanvullende systemen en modules.

### RegisterBlast

Voor de beoordeling van RegisterBlast is gebruikgemaakt van productdocumentatie en gebruikershandleidingen van onderwijsinstellingen die het product gebruiken. Deze bronnen geven inzicht in de beschikbare functionaliteit en het praktische gebruik van de applicatie. Verschillen in configuratie tussen onderwijsinstellingen maken het onzeker of dezelfde functionaliteit binnen de Hanze beschikbaar zal zijn.

### Maatwerk

De maatwerkoplossing is beoordeeld op basis van de technische haalbaarheid van het realiseren van de requirements. Deze beoordeling is onderbouwd met technische documentatie en informatie over de bestaande Hanzeomgeving. Voor requirements die afhankelijk zijn van nog niet bevestigde integraties of organisatorische afspraken blijft onzekerheid bestaan.

## Resultaten van MCA

### Must-requirements

Tabel @tbl:mca-must-results geeft de beoordeling van de 25 `Must`-criteria weer. De resultaten maken onderscheid tussen volledige ondersteuning, gedeeltelijk geverifieerde ondersteuning en criteria waarvoor onvoldoende bewijs beschikbaar is.

| Oplossing          | 3  | 2–3 | 1–3 | ? | Totaal |
|--------------------|---:|----:|----:|--:|-------:|
| Maatwerk           | 25 | 0   | 0   | 0 | 25     |
| Academy Attendance | 14 | 6   | 2   | 3 | 25     |
| RegisterBlast      | 11 | 5   | 5   | 4 | 25     |

: Beoordeling van de Must-criteria {#tbl:mca-must-results}

De beoordeling laat zien dat alle `Must`-criteria technisch haalbaar zijn voor de maatwerkoplossing. Voor Academy Attendance en RegisterBlast is bij respectievelijk 11 en 14 criteria nog geen volledige ondersteuning aangetoond.

Van geen van de alternatieven is aangetoond dat deze niet aan een `Must`-criterium kunnen voldoen. Door de resterende onzekerheden kan echter nog niet worden vastgesteld of Academy Attendance en RegisterBlast aan alle `Must`-criteria voldoen.

### Gewogen beoordeling

De gewogen beoordeling bestaat uit 13 `Should`- en zeven `Could`-criteria, met een gezamenlijk gewicht van 305. Op basis van de beoordelingsschaal bedraagt de maximaal haalbare gewogen score 915 punten. Tabel @tbl:mca-weighted-results geeft de onder- en bovengrens voor iedere oplossing weer. @fig:mca-scorebereik geeft de bandbreedtes van de gewogen scores per oplossing grafisch weer.

![Bandbreedtes van de gewogen MCA-scores](assets/generated/mca_scorebereik.png){#fig:mca-scorebereik width=95%}

| Oplossing          | Ondergrens (punten) | Bovengrens (punten) | Ondergrens (%) | Bovengrens (%) |
|--------------------|--------------------:|--------------------:|---------------:|---------------:|
| Maatwerk           | 835                 | 915                 | 91,3           | 100,0          |
| Academy Attendance | 433                 | 875                 | 47,3           | 95,6           |
| RegisterBlast      | 517                 | 875                 | 56,5           | 95,6           |

: Resultaten van de gewogen MCA {#tbl:mca-weighted-results}

De maatwerkoplossing heeft de hoogste onder- en bovengrens. De bandbreedtes van de scores overlappen echter, waardoor de gewogen beoordeling op zichzelf geen definitieve rangschikking oplevert. De bredere bandbreedtes van Academy Attendance en RegisterBlast weerspiegelen de resterende onzekerheden in de beoordeling.

## Gevoeligheidsanalyse



## Praktische en organisatorische afwegingen



## Conclusie

