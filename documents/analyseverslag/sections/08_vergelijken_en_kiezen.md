# Vergelijken van oplossingen {#sec:mca-vergelijking}

## Inleiding

In @sec:oplossingen zijn verschillende oplossingen voor de Sign-Up Tool onderzocht. Op basis van de initiële screening zijn drie oplossingen geselecteerd voor verder onderzoek: Academy Attendance, RegisterBlast en een maatwerkoplossing.

Dit hoofdstuk vergelijkt de drie oplossingen aan de hand van de relevante requirements. Het doel is om hun sterke punten, beperkingen en onzekerheden in kaart te brengen en een basis te bieden voor een onderbouwde oplossingskeuze.

## Criteria voor de vergelijking

De requirements uit @sec:requirements vormen de primaire basis voor het vergelijken van de oplossingen. Hiermee blijft de oplossingskeuze herleidbaar tot de behoeften van de stakeholders en de organisatorische en technische randvoorwaarden.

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

### Beoordelingsschaal

Elk criterium wordt beoordeeld op een vierpuntsschaal. De score geeft aan in welke mate de oplossing de betreffende requirement ondersteunt. Bij onvoldoende bewijs krijgt het criterium de status Niet geverifieerd en geen numerieke score. @tbl:mca-beoordelingsschaal geeft de gehanteerde beoordelingsschaal weer.

| Score | Beoordeling      | Betekenis |
|:-----:|------------------|-----------|
| 3     | Volledig         | De volledige requirement wordt ondersteund. |
| 2     | Grotendeels      | De requirement wordt grotendeels ondersteund, met beperkte functionele tekortkomingen. |
| 1     | Gedeeltelijk     | Slechts een beperkt deel van de requirement wordt ondersteund. |
| 0     | Niet ondersteund | De requirement wordt aantoonbaar niet ondersteund. |
| ?     | Niet geverifieerd | Onvoldoende bewijs voor een beoordeling. |
| 2–3 | Grotendeels geverifieerd | Het grootste deel is aangetoond, volledige ondersteuning is nog onzeker. |
| 1–3 | Gedeeltelijk geverifieerd | Een deel is aangetoond, volledige ondersteuning is nog onzeker. |

: Beoordelingsschaal voor de multicriteria-analyse {#tbl:mca-beoordelingsschaal}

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

De drie oplossingen zijn afzonderlijk beoordeeld aan de hand van de criteria. Per criterium zijn de beoordelingsscore, onderbouwing en gebruikte bronnen vastgelegd in @sec:mca. Wanneer functionaliteit niet volledig kon worden geverifieerd, zijn de resterende onzekerheden gedocumenteerd.

Het uitsluiten van deze criteria uit de berekening zou betekenen dat de vergelijking voor iedere oplossing andere criteria hanteert. Om dit te voorkomen, hanteert de MCA een onder- en bovengrens per oplossing. De ondergrens gaat uit van de laagst mogelijke score voor alle niet-geverifieerde criteria en de bovengrens van de hoogst mogelijke score. De reeds vastgestelde scores blijven hierbij ongewijzigd. Deze grenzen geven de bandbreedte van mogelijke uitkomsten weer, in plaats van één definitieve totaalscore.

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

@tbl:mca-must-results geeft de beoordeling van de 25 `Must`-criteria weer. De resultaten maken onderscheid tussen volledige ondersteuning, gedeeltelijk geverifieerde ondersteuning en criteria waarvoor onvoldoende bewijs beschikbaar is.

| Oplossing          | 3  | 2–3 | 1–3 | ? | Totaal |
|--------------------|---:|----:|----:|--:|-------:|
| Maatwerk           | 25 | 0   | 0   | 0 | 25     |
| Academy Attendance | 14 | 6   | 2   | 3 | 25     |
| RegisterBlast      | 11 | 5   | 5   | 4 | 25     |

: Beoordeling van de Must-criteria {#tbl:mca-must-results}

Op basis van de beschikbare informatie worden alle `Must`-criteria voor de maatwerkoplossing als technisch haalbaar beoordeeld. Voor Academy Attendance en RegisterBlast is bij respectievelijk 11 en 14 criteria nog geen volledige ondersteuning aangetoond.

Van geen van de alternatieven is aangetoond dat deze niet aan een `Must`-criterium kunnen voldoen. Door de resterende onzekerheden kan echter nog niet worden vastgesteld of Academy Attendance en RegisterBlast aan alle `Must`-criteria voldoen.

### Gewogen beoordeling

De gewogen beoordeling bestaat uit 13 `Should`- en zeven `Could`-criteria, met een gezamenlijk gewicht van 305. Op basis van de beoordelingsschaal bedraagt de maximaal haalbare gewogen score 915 punten. @tbl:mca-weighted-results geeft de onder- en bovengrens voor iedere oplossing weer. @fig:mca-scorebereik geeft de bandbreedtes van de gewogen scores per oplossing grafisch weer.

![Bandbreedtes van de gewogen MCA-scores](assets/generated/mca_scorebereik.png){#fig:mca-scorebereik width=95%}

| Oplossing          | Ondergrens (punten) | Bovengrens (punten) | Ondergrens (%) | Bovengrens (%) |
|--------------------|--------------------:|--------------------:|---------------:|---------------:|
| Maatwerk           | 835                 | 915                 | 91,3           | 100,0          |
| Academy Attendance | 433                 | 875                 | 47,3           | 95,6           |
| RegisterBlast      | 517                 | 875                 | 56,5           | 95,6           |

: Resultaten van de gewogen MCA {#tbl:mca-weighted-results}

De bovengrens van beide SaaS-oplossingen is beperkt tot 875 punten door NF-MA-07, dat betrekking heeft op zelfstandige aanpassing en doorontwikkeling. Beide producten krijgen een score van 1 voor dit criterium. Bij een gewicht van 20 resulteert dit in een verschil van 40 punten ten opzichte van de maximaal haalbare score.

De maatwerkoplossing heeft de hoogste onder- en bovengrens. De bandbreedtes van de scores overlappen echter, waardoor de gewogen beoordeling op zichzelf geen definitieve rangschikking oplevert. De bredere bandbreedtes van Academy Attendance en RegisterBlast weerspiegelen de resterende onzekerheden in de beoordeling.

## Gevoeligheidsanalyse

De gevoeligheidsanalyse onderzoekt in hoeverre de resterende onzekerheden en de gekozen gewichten de resultaten van de MCA beïnvloeden en of veranderingen in deze factoren de positie van de oplossingen veranderen.

### Gevoeligheid voor onzekerheden

De bandbreedtes van de scores van de oplossingen overlappen. Om de invloed van de resterende onzekerheden vast te stellen, gebruikt de analyse de ondergrens van de maatwerkoplossing als referentie. @tbl:mca-sensitivity-uncertainty laat zien hoeveel aanvullende punten Academy Attendance en RegisterBlast nodig hebben om deze ondergrens van 835 punten te evenaren.

| Oplossing | Ondergrens | Bovengrens | Benodigde aanvullende punten | Benodigd deel van onzekere punten |
|---|---:|---:|---:|---:|
| Academy Attendance | 433 | 875 | 402 | 91,0% |
| RegisterBlast | 517 | 875 | 318 | 88,8% |

: Benodigde aanvullende punten om de ondergrens van maatwerk te evenaren {#tbl:mca-sensitivity-uncertainty}

Academy Attendance moet 91,0% en RegisterBlast 88,8% van de resterende mogelijke punten behalen om de ondergrens van de maatwerkoplossing te evenaren. Beide oplossingen moeten dus vrijwel alle resterende mogelijke punten behalen.

Ook de beoordeling van de maatwerkoplossing bevat onzekerheden. @tbl:mca-sensitivity-custom geeft de criteria weer die bijdragen aan de bandbreedte van de score.

| ID | Criterium | Score | Gewicht | Extra punten |
|---|---|---:|---:|---:|
| FN-DRO-07 | Studenten handmatig registreren | 2–3 | 16 | 16 |
| FN-CON-05 | Evenementen beperken tot groepen of selecties | 1–3 | 12 | 24 |
| NF-MA-07 | Interne ontwikkelbaarheid en doorontwikkeling | 1–3 | 20 | 40 |
| | **Totaal** | | | **80** |

: Onzekerheden in de gewogen beoordeling van maatwerk {#tbl:mca-sensitivity-custom column-widths="18,43,10,13,16"}

De bovengrens van beide SaaS-oplossingen bedraagt 875 punten doordat beide een score van 1 hebben gekregen voor NF-MA-07. Bij een gewicht van 20 resulteert dit in een verschil van 40 punten ten opzichte van de maximaal haalbare score van 915 punten. Zodra de maatwerkoplossing minimaal 40 aanvullende punten behaalt, kunnen beide SaaS-oplossingen binnen de huidige beoordeling en weging geen hogere score behalen.

Omdat NF-MA-07 het enige criterium is dat de bovengrens van beide SaaS-oplossingen beperkt, onderzoekt de analyse ook een scenario waarin dit criterium buiten beschouwing blijft. Het maximaal haalbare puntenaantal bedraagt in dit scenario 855 punten. @tbl:mca-sensitivity-ma07 geeft de resultaten weer.

| Oplossing | Oorspronkelijke score | Score zonder NF-MA-07 |
|---|---:|---:|
| Maatwerk | 91,3–100% | 95,3–100% |
| Academy Attendance | 47,3–95,6% | 48,3–100% |
| RegisterBlast | 56,5–95,6% | 58,1–100% |

: Gevoeligheid van de MCA-resultaten voor NF-MA-07 {#tbl:mca-sensitivity-ma07}

In dit scenario hebben alle drie de oplossingen een bovengrens van 100%. Het verschil tussen de oorspronkelijke bovengrenzen is daarmee volledig toe te schrijven aan NF-MA-07. De maatwerkoplossing behoudt echter ook zonder dit criterium de hoogste ondergrens.

### Gevoeligheid voor gewichten

De oorspronkelijke gewichten van de criteria zijn gebaseerd op het ingeschatte belang en de noodzaak van ieder requirement. Omdat dit subjectieve inschattingen zijn, onderzoekt de analyse twee alternatieve wegingsscenario's om de invloed hiervan op de resultaten vast te stellen.

- Gelijke gewichten: alle gewogen criteria krijgen een gewicht van 1. Dit neemt de verschillen tussen de oorspronkelijke prioriteitsscores weg en maakt inzichtelijk welke invloed deze verschillen hebben op de resultaten.
- Zwaardere `Should`-criteria: de oorspronkelijke gewichten van de `Should`-criteria verdubbelen, terwijl de gewichten van de `Could`-criteria gelijk blijven. Dit scenario onderzoekt het effect van een groter gewicht voor requirements met een hogere prioriteit.

In beide scenario's veranderen alleen de gewichten van de criteria. De beoordelingsscores blijven ongewijzigd. Hierdoor kan de analyse de invloed van de gewichten afzonderlijk onderzoeken.  @tbl:mca-sensitivity-weights geeft de resultaten weer.

| | Oorspronkelijk | Gelijk | Should × 2 |
|---|---:|---:|---:|
| **Totaalgewicht** | 305 | 20 | 533 |
| **Max. punten** | 915 | 60 | 1599 |
| Maatwerk (punten) | 835–915 | 55–60 | 1463–1599 |
| Maatwerk (%) | 91,3–100% | 91,7–100% | 91,5–100% |
| Academy Attendance (punten) | 433–875 | 28–58 | 773–1519 |
| Academy Attendance (%) | 47,3–95,6% | 46,7–96,7% | 48,3–95,0% |
| RegisterBlast (punten) | 517–875 | 35–58 | 893–1519 |
| RegisterBlast (%) | 56,5–95,6% | 58,3–96,7% | 55,8–95,0% |

: MCA-resultaten per wegingsscenario {#tbl:mca-sensitivity-weights column-widths="40,20,20,20"}

De alternatieve wegingsscenario's leiden tot kleine veranderingen in de bandbreedtes van de scores. Geen enkele onder- of bovengrens verandert met meer dan 1,9 procentpunt. De maatwerkoplossing behoudt in beide scenario's de hoogste onder- en bovengrens.

### Invloed van openstaande Must-criteria

Veranderingen in de weging van de `Should`- en `Could`-criteria hebben geen invloed op de beoordeling van de `Must`-criteria. Deze blijven harde voorwaarden voor het bepalen van de geschiktheid van een oplossing.

Voor Academy Attendance en RegisterBlast bestaan nog onzekerheden over verschillende `Must`-criteria. Deze hebben onder andere betrekking op het aanmaken en beheren van tijdslots, deelnemersoverzichten, dataminimalisatie, autorisatie en gelijktijdige registraties.

Een hogere gewogen score kan niet compenseren voor een `Must`-criterium waaraan een oplossing niet voldoet. De verificatie van deze criteria heeft daarom voorrang op de verificatie van de gewogen criteria.

### Conclusie gevoeligheidsanalyse

De maatwerkoplossing behoudt in alle onderzochte scenario's de hoogste ondergrens. Hoewel dit de maatwerkoplossing een sterke positie geeft, verhindert de overlap tussen de bandbreedtes een definitieve rangschikking van de oplossingen.

De beperkte invloed van de onderzochte wegingsscenario's laat zien dat de resultaten niet sterk afhankelijk zijn van de oorspronkelijke prioriteitsscores. Dit valideert echter niet de requirements of hun prioritering. De resterende onzekerheden in de beoordeling van de individuele criteria hebben een grotere invloed op de resultaten. Vervolgonderzoek kan zich daarom beter richten op het verifiëren van functionaliteit dan op het verder verfijnen van de gewichten.

Bij de verdere vergelijking spelen ook de praktische en organisatorische gevolgen van iedere oplossing een rol. Daarnaast blijft het onderscheid tussen de technische haalbaarheid van maatwerk en de beschikbare functionaliteit van bestaande producten van belang.

## Praktische en organisatorische afwegingen

De MCA geeft inzicht in de mate waarin de oplossingen aansluiten op de requirements. Ondersteuning van afzonderlijke requirements betekent echter niet automatisch dat een oplossing de beoogde workflow als geheel ondersteunt. Daarom kijken we ook naar de praktische en organisatorische gevolgen van iedere oplossing.

### Workflow en integratie

Academy Attendance wordt momenteel binnen de Hanze gebruikt voor aanwezigheidsregistratie. Dit biedt een bestaande organisatorische en technische basis. De registratiemodule was ten tijde van het interview echter niet in gebruik en er was geen actieve Brightspace-integratie (zie @sec:aa).

De leverancier beschrijft een assessmentworkflow waarbij EduTasQ een planning genereert en deze overzet naar Academy Attendance. Het is nog onduidelijk of Academy Attendance zelfstandig tijdslots kan genereren zonder EduTasQ [@aaAssessmentPlanning; @edutasqAssessmentPlanning].

De onderzochte workflows van RegisterBlast richten zich voornamelijk op examinering en toetscentra. Capaciteit, beschikbaarheid en toestemming voor deelname aan examens worden gedeeltelijk op locatieniveau beheerd in plaats van per assessment [@rbUCSDInstructor; @rbMississippiProcurement; @rbUNLVFaculty].

Het blijft onduidelijk of medewerkers zelfstandig tijdslots kunnen genereren, capaciteit en pauzes kunnen configureren en bestaande assessmentplanningen kunnen aanpassen. Hierdoor is nog niet vastgesteld of RegisterBlast de beoogde workflow kan ondersteunen zonder aanvullende administratieve handelingen of aanpassingen aan het onderwijsproces.

Een maatwerkoplossing kan specifiek rond de beoogde registratieworkflow worden ontworpen. Dit vermindert de noodzaak om het onderwijsproces aan te passen aan een bestaand product. Daar staat tegenover dat de Hanze de vereiste functionaliteit en Brightspace-integratie nog moet ontwikkelen en valideren. Daarnaast brengt maatwerk aanvullende verantwoordelijkheden met zich mee op het gebied van eigenaarschap, technisch onderhoud en doorontwikkeling.

### Implementatie, beheer en kosten

Bij beide bestaande producten verzorgt de leverancier het technische onderhoud en de productontwikkeling. Academy Attendance heeft daarnaast als voordeel dat de Hanze het product al afneemt. De implementatie van aanvullende modules en integraties vereist echter nog configuratie, testen en organisatorische afstemming.

De maatwerkoplossing vereist in eerste instantie softwareontwikkeling, gevolgd door hosting, technisch onderhoud en doorontwikkeling. De Hanze heeft de verantwoordelijkheden voor deze activiteiten nog niet vastgesteld.

Betrouwbare kostenramingen voor de drie alternatieven zijn niet beschikbaar. Een financiële vergelijking vereist informatie over licenties, implementatie, infrastructuur, ontwikkeling en onderhoudskosten op lange termijn. Het huidige onderzoek kan daarom niet vaststellen welke oplossing financieel de voorkeur heeft.

### Organisatorische kaders

Het architectuurkader van de Hanze geeft de voorkeur aan SaaS-oplossingen. De Hanze moet afwijkingen van deze voorkeur per implementatietraject beoordelen en onderbouwen [@hanze2026applicatiekader, pp. 5-6].

Vanuit BS&IT bestaat daarnaast belangstelling voor de mogelijkheden van interne softwareontwikkeling binnen de Hanze. Dit vormt een aanvullende organisatorische afweging bij de oplossingskeuze, maar is geen afzonderlijke doelstelling van deze afstudeeropdracht (zie @sec:bsit).

Een maatwerkoplossing moet daarom voldoende meerwaarde bieden ten opzichte van bestaande producten om de aanvullende ontwikkel- en beheerinspanningen te rechtvaardigen.

Voordat een oplossing in productie kan worden genomen, moet deze voldoen aan de toepasselijke productievoorwaarden. Hieronder vallen de privacyquickscan, een eventuele verwerkersovereenkomst, eigenaarschap en onderhoud, documentatie van technische keuzes en goedkeuring van de Brightspace-integratie. De afzonderlijke beoordeling van deze voorwaarden is opgenomen in @sec:mca.

## Conclusie

De vergelijking geeft voldoende aanleiding om maatwerk als haalbare oplossingsrichting te beschouwen. De maatwerkoplossing behaalt daarnaast de hoogste ondergrens in de MCA. Academy Attendance en RegisterBlast blijven potentiële alternatieven, maar hun geschiktheid hangt af van de verificatie van de resterende `Must`-criteria en de mate waarin zij de beoogde workflow ondersteunen.

Bij de selectie van een oplossing spelen ook de implementatie-inspanning, het onderhoud op lange termijn, de financiële gevolgen en de organisatorische doelstellingen van de Hanze een rol.
