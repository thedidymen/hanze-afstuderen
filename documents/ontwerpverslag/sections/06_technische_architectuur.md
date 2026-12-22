# Technische architectuur

Dit hoofdstuk beschrijft de voorgestelde technische architectuur van de Sign-Up Tool. De architectuur vertaalt de ontwerpprincipes en requirements naar componenten, verantwoordelijkheden en integratiemechanismen. De focus ligt op de POC, maar het hoofdstuk benoemt ook elementen die nog binnen de Hanze-omgeving moeten worden gevalideerd.

## Architectuurkeuze en onderbouwing

De Sign-Up Tool is ontworpen als een modulaire Django-applicatie met een PostgreSQL-database. Django rendert de HTML-pagina's met templates. Daarbij gebruikt de applicatie Brightspace UI Web Components. Samen met client-side JavaScript zorgen deze voor een herkenbare en interactieve interface. De planningspreview gebruikt JavaScript voor directe feedback. De backend valideert de planning voordat deze wordt opgeslagen [@djangoDocumentation; @brightspaceUiCore].

Eén deploybare applicatie heeft de voorkeur boven een aparte frontend en backend. Dit vermindert de complexiteit van de configuratie, communicatie en het onderhoud van de POC en sluit aan op de beperkte beschikbare ontwikkeltijd. De scheiding van verantwoordelijkheden vindt plaats binnen de code, in plaats van via onafhankelijke services. Hiermee voldoet het ontwerp aan requirement NF-MA-04, die de scheiding van presentatie, integratie en data vereist [@hanze2026applicatiekader, pp. 9-10].

De Brightspace-integratie is gescheiden van de applicatielogica. De tool verkrijgt gebruikersidentiteit, rollen en coursecontext via LTI 1.3 en vertaalt deze naar het interne datamodel. Hierdoor werken de evenement- en registratieprocessen zonder direct afhankelijk te zijn van de specifieke structuur van Brightspace-responses. Dit maakt testen met gesimuleerde LTI-contextdata ook mogelijk.

## Systeemcontext en componenten

Brightspace is het startpunt voor studenten, docenten en regisseurs. De Sign-Up Tool is een externe webapplicatie die vanuit een link in een Brightspace-course kan worden gestart. De tool beheert evenementen, tijdslots en registraties en slaat deze op in de eigen database.

![Systeemcontext en componenten van de Sign-Up Tool](assets/generated/architectuur_componenten.png){#fig:architectuur_componenten width=90%}

De Brightspace-engineers moeten de tool registreren en uitrollen voordat een geautoriseerde gebruiker de bijbehorende link aan de course kan toevoegen. Binnen de POC is elk evenement gekoppeld aan één course. De applicatie wordt niet binnen Brightspace geïnstalleerd: ze draait onafhankelijk en wordt bij voorkeur binnen een Brightspace-pagina getoond [@d2lLtiAdvantage].

LTI 1.3 geeft de Sign-Up Tool informatie over de gebruiker die de applicatie opent, waaronder identiteit, rol en coursecontext. Het geeft echter geen informatie over alle studenten die in die course zijn ingeschreven. Als een docent of regisseur handmatig een student wil registreren die de Sign-Up Tool nog niet heeft gebruikt, is deze student niet bij de tool bekend.
Om dit te ondersteunen, kan de applicatie gebruikmaken van de Names and Role Provisioning Services (NRPS). Dit is een aanvullende LTI-service waarmee de tool een lijst van studenten kan ophalen, mits Brightspace hiervoor de juiste permissies verleent [@1edtechLtiImplementation].

Voor zelfregistratie door studenten is NRPS niet nodig. De service is vooral relevant wanneer docenten en regisseurs registraties beheren. De beschikbaarheid ervan binnen de Brightspace-omgeving van de Hanze moet nog worden geverifieerd.

De algemene Brightspace REST API (Representational State Transfer Application Programming Interface) maakt geen deel uit van het initiële ontwerp. De verwachting is dat de relevante integratie kan worden gerealiseerd met LTI 1.3 en, waar nodig, NRPS.

## Drielaagsarchitectuur

### Presentatielaag (frontend)

De presentatielaag bestaat uit Django-templates, HTML, Cascading Style Sheets (CSS) en Brightspace UI Web Components. De server rendert de pagina's. Kleine JavaScript-modules ondersteunen interacties die baat hebben bij directe feedback, zoals de preview van het gegenereerde schema. De browser mag de registratieregels en permissies niet zelfstandig afdwingen.

De Sign-Up Tool wordt bij voorkeur via een iframe geïntegreerd in de Brightspace-course. Omdat deze weergave afhankelijk is van browser- en beveiligingsinstellingen, kan de applicatie indien nodig in een apart venster worden geopend. In beide gevallen blijft LTI 1.3 het integratiemechanisme. De geïntegreerde weergave moet nog binnen de Hanze-omgeving worden gevalideerd.

### Applicatielaag (backend)

De applicatielaag bevat de Django-views, business services en LTI-integratieadapter. Views ontvangen requests en retourneren responses; de services verzorgen de evenementconfiguratie, tijdslotgeneratie, registraties, wijzigingen, annuleringen en overrides door docenten of regisseurs.

De server controleert de autorisatie voordat een gebruiker toegang krijgt tot gegevens of deze kan wijzigen. Wanneer een gebruiker de Sign-Up Tool vanuit Brightspace opent, ontvangt de LTI-adapter informatie over de gebruiker, diens rol en de coursecontext. De adapter valideert deze gegevens, waarna de applicatie controleert of de gebruiker en course al bekend zijn in de lokale database. Indien nodig maakt de applicatie deze aan. Bij volgende bezoeken hergebruikt ze de bestaande gegevens.

### Datalaag

PostgreSQL bewaart courses, gebruikers, evenementen, beschikbaarheidsperiodes, tijdslots en individuele registraties. Django-modellen en databaseregels bewaken de relaties en voorkomen dubbele registraties. Hoofdstuk 7 legt de entiteiten en regels vast in het datamodel.

Registraties en tijdslotwijzigingen gebruiken atomaire databasetransacties. De applicatie vergrendelt eerst het bijbehorende `Event`-record en controleert vervolgens de capaciteit en overige voorwaarden. Zo kan een gelijktijdige aanvraag de maximumcapaciteit niet onbedoeld overschrijden. PostgreSQL ondersteunt deze vergrendeling; SQLite biedt geen vergelijkbare werking van `SELECT FOR UPDATE` [@djangoDocumentation].

## Brightspace- en LTI-integratie

LTI 1.3 is het voorgestelde integratieprotocol. De basisintegratie bestaat uit drie configuratiestappen in Brightspace: toolregistratie, deployment en het aanmaken van een courselink [@d2lLtiAdvantage].

Een gebruiker opent de link en Brightspace start een OpenID Connect-proces. De Sign-Up Tool ontvangt via LTI 1.3 een digitaal ondertekend identiteitstoken. De applicatie controleert of het token afkomstig is van de juiste Brightspace-omgeving, bedoeld is voor de Sign-Up Tool en bij een geldige LTI-koppeling hoort. Daarnaast controleert de applicatie of het token nog geldig is en niet opnieuw wordt gebruikt. Pas na deze controles vertrouwt de applicatie de ontvangen informatie [@1edtechLtiImplementation].

![LTI 1.3-launch en applicatietoegang](assets/generated/lti_launch_sequence.png){#fig:lti_launch_sequence width=95%}

Voor lokale ontwikkeling kan een gesimuleerde LTI-omgeving worden gebruikt om het starten van de Sign-Up Tool vanuit Brightspace na te bootsen. Deze omgeving verstuurt digitaal ondertekende testgegevens waarmee de authenticatie en integratie getest kunnen worden. Lokale testgegevens vormen in een echte deployment nooit een geldig bewijs van identiteit. Daarmee toont een lokale test ook nog niet aan dat de integratie binnen de Hanze-omgeving werkt.

De Sign-Up Tool wordt bij voorkeur binnen de Brightspace-course weergegeven via een iframe. Hiervoor moet rekening worden gehouden met browserbeperkingen, sessiebeheer en beveiligingsinstellingen. Tijdens de realisatie wordt onderzocht en getest hoe deze geïntegreerde weergave met LTI 1.3 kan worden gerealiseerd.

Wanneer een ingebedde weergave niet mogelijk blijkt, kan de applicatie als alternatief in een apart venster worden geopend. Tijdens de POC moet de werking binnen de Brightspace-omgeving van de Hanze worden gevalideerd.

## Authenticatie, autorisatie en beveiliging

Studenten, docenten en regisseurs gebruiken een gevalideerde LTI-identiteit uit Brightspace. Binnen de applicatie worden deze rollen vertaald naar twee functionele rollen: student en medewerker. De medewerkersrol omvat docenten en regisseurs; functioneel maakt de applicatie geen onderscheid tussen hen.

Brightspace geeft via LTI 1.3 de rollen van de gebruiker door aan de Sign-Up Tool. Binnen Brightspace worden de rollen vertaald naar gestandaardiseerde LTI-rollen. De Sign-Up Tool vertaalt deze vervolgens naar de eigen applicatierollen Student en Medewerker (NF-AUT-02).

De roltoewijzing binnen Brightspace wordt beheerd door de Brightspace-beheerders. Tijdens de integratie wordt gecontroleerd of de ontvangen rollen overeenkomen met de verwachte rollen en of de applicatie de juiste rechten toekent.

De applicatie controleert de toegang tot een evenement aan de hand van de geauthenticeerde coursecontext. Studenten zien hun eigen registratie, maar niet die van andere deelnemers. Medewerkers beheren evenementen en zien deelnemers binnen hun geautoriseerde course.

De backend handhaaft de openings- en sluitingstijden, annuleringsdeadlines en capaciteitslimieten en voorkomt dubbele registraties. Wanneer een tijdslotwijziging mislukt, blijft de oorspronkelijke registratie behouden. Medewerkers kunnen na expliciete bevestiging de capaciteit overschrijden.

De applicatie verwerkt alleen persoonsgegevens die nodig zijn voor de planning of registratie. Beoordelingen worden niet in de applicatie geregistreerd. Tijdens het bouwen en testen gebruikt de applicatie fictieve gegevens. Echte gegevens worden pas gebruikt nadat een privacyassessment heeft plaatsgevonden (NF-PS-01, NF-PS-02, NF-PS-03, NF-PS-05). HTTPS (Hypertext Transfer Protocol Secure), server-side autorisatie, Cross-Site Request Forgery (CSRF)-tokens en securityheaders maken deel uit van de beoogde implementatie.

## Open technische punten

TO DO: is dit onderdeel nodig? Het voelt nog wat vaag.

De volgende zaken staan nog open of zijn niet bekend:

- Beschikbaarheid van een Brightspace-testomgeving.
- De exacte Hanze-rolmapping en de set gebruikersclaims die worden gedeeld.
- Het werkelijke gedrag van iframes, Content Security Policy (CSP) en sessies binnen Hanze Brightspace.

Deze punten worden tijdens de implementatie verder onderzocht.


Brightspace biedt verschillende API's voor het ophalen van groeps- en sectielidmaatschappen. Groepen en secties worden niet als afzonderlijke context meegegeven bij een standaard LTI-launch. Het beperken van evenementen tot specifieke groepen of secties vereist daarom mogelijk aanvullende API-integratie en toegangsrechten binnen de Hanze. Deze functionaliteit vormt een optionele uitbreiding van het bestaande toegangsmodel op basis van de coursecontext [@d2lOrgUnitsRoleMapping; @d2lGroupsApi].