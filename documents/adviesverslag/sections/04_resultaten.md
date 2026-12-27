# Resultaten van de analyse

Dit hoofdstuk geeft een samenvatting van de resultaten van het onderzoek die relevant zijn voor de selectie van een oplossing [@vanderzande2026analyse]. 

## Behoefte en beoogde meerwaarde

De analyse laat zien dat het probleem verder gaat dan het aanbieden van een registratiemogelijkheid aan studenten. De opleiding Verpleegkunde heeft behoefte aan ondersteuning van het volledige registratieproces, inclusief het aanmaken en beheren van tijdslots, studentenregistraties en deelnemersoverzichten.

Een geschikte oplossing moet het administratieve werk verminderen, de flexibiliteit verbeteren en meer inzicht en controle bieden over het registratieproces en de beschikbare tijdslots. Integratie met Brightspace biedt studenten en medewerkers toegang tot de registratiefunctionaliteit vanuit hun bestaande Learning Management System (LMS).

Hoewel de requirements gericht zijn op breder gebruik binnen de Hanze, is de toepasbaarheid ervan bij andere opleidingen nog niet gevalideerd.

## Evaluatie van de alternatieven

De analyse begon met een marktonderzoek om potentiële oplossingen te vinden. Op basis van de initiële beoordeling van de `Must`-requirements bleven drie oplossingen over voor verdere analyse: Academy Attendance, RegisterBlast en een maatwerkoplossing.

Met behulp van een MCA zijn de geselecteerde oplossingen met elkaar vergeleken. De MCA beoordeelt de 25 `Must`-criteria afzonderlijk en past een gewogen beoordeling toe op de 20 criteria die voortkomen uit de `Should`- en `Could`-requirements. Om rekening te houden met de onzekerheden in het beschikbare bewijs, geeft de MCA de gewogen resultaten weer met een onder- en bovengrens. @tbl:advies-mca-resultaten geeft een samenvatting van de resultaten [@vanderzande2026analyse].

| Oplossing          | `Must`-criteria (score 3) | Gewogen MCA-score |
|--------------------|------------------------:|------------------:|
| Maatwerk           |                   25/25 |        91,3–100%  |
| Academy Attendance |                   14/25 |        47,3–95,6% |
| RegisterBlast      |                   11/25 |        56,5–95,6% |

: Samenvatting van de MCA-resultaten {#tbl:advies-mca-resultaten}

Uit de analyse blijkt dat alle `Must`-criteria technisch haalbaar zijn voor de maatwerkoplossing. Voor Academy Attendance en RegisterBlast kon de analyse bij respectievelijk 11 en 14 criteria geen volledige ondersteuning vaststellen.

De maatwerkoplossing behaalt de hoogste ondergrens in de gewogen beoordeling. De oplossing behoudt deze positie onder alternatieve wegingsscenario's en wanneer het criterium voor onafhankelijke ontwikkeling en modificatie (NF-MA-07) buiten beschouwing blijft.

De bandbreedtes van de scores overlappen echter, waardoor een definitieve rangschikking niet mogelijk is. Daarnaast betreft de beoordeling van de maatwerkoplossing de technische haalbaarheid en niet de bestaande functionaliteit. Dat functionaliteit bij bestaande producten niet is geverifieerd, betekent niet dat deze ontbreekt.

Naast de resultaten van de MCA speelt de mate waarin de oplossingen de beoogde workflow ondersteunen een rol bij het bepalen van hun geschiktheid.

- Academy Attendance: biedt registratiefunctionaliteit voor onderwijsactiviteiten. Het blijft echter onzeker of Academy Attendance onafhankelijk van EduTasQ tijdslots kan genereren.
- RegisterBlast: ondersteunt voornamelijk examengerichte workflows. Het blijft onduidelijk of deze workflows ook het beoogde registratieproces kunnen ondersteunen zonder veranderingen aan het bestaande onderwijsproces.
- Maatwerkoplossing: de beoogde registratieworkflow vormt de basis van de oplossing. De functionaliteit moet echter nog worden ontwikkeld en gevalideerd.

## Praktische en organisatorische overwegingen

Het architectuurkader van de Hanze geeft de voorkeur aan oplossingen op basis van Software as a Service (SaaS). Afwijkingen van deze voorkeur moeten worden onderbouwd [@hanze2026applicatiekader, pp. 5-6]. Tegelijkertijd onderzoekt Business Support & IT (BS&IT) de mogelijkheden en organisatorische voorwaarden voor interne softwareontwikkeling binnen de Hanze. De Sign-Up Tool biedt een praktische usecase voor dit onderzoek [@vanderzande2026analyse]. Dit vormt een organisatorische afweging, maar is geen afzonderlijke doelstelling van dit afstudeerproject.

Academy Attendance is momenteel binnen de Hanze in gebruik voor aanwezigheidsregistratie. Dit biedt een bestaande organisatorische en technische basis. De registratiefunctionaliteit en de integratie met Brightspace vereisen echter verder onderzoek.

Bij Academy Attendance en RegisterBlast ligt het technisch onderhoud bij de leverancier. De Hanze blijft verantwoordelijk voor onder andere het functioneel beheer en de integratie met de bestaande digitale omgeving.

Een maatwerkoplossing biedt meer controle over de functionaliteit en de verdere ontwikkeling van de oplossing. De verantwoordelijkheden voor ontwikkeling, eigenaarschap en onderhoud zijn echter nog niet vastgesteld.

Betrouwbare inschattingen van de implementatiekosten en de onderhoudskosten op lange termijn zijn voor de drie oplossingen niet beschikbaar. Het huidige onderzoek kan daarom niet vaststellen welke oplossing financieel de voorkeur heeft.
