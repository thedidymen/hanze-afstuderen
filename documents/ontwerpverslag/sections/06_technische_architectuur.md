# Technische architectuur

Dit hoofdstuk beschrijft de voorgestelde technische architectuur van de Sign-Up Tool. De architectuur vertaald de ontwerp principes en requirements in components, verantwoordelijkheden en integratie mechanismen. Het focues op de proof of concept (POC), maar indentificeerd ook elementen die nog gevalideerd moeten worden binnen de Hanze omgeving. 

##  Architectuurkeuze en onderbouwing

De Sign-Up Tool is ontworpen als een modulaire Django-applicatie met een PostgreSQL-database. Django rendert de HTML-pagina's met templates. Hierbij wordt gebruikgemaakt van de Brightspace UI Web Components. In combinatie met client-side JavaScript wordt gezorgd voor een herkenbare en interactieve interface. De planningpreview gebruikt JavaScript voor directe feedback. De backend valideert de planning voordat deze wordt opgeslagen [@djangoDocumentation; @brightspaceUiCore].

Een enkele deploybare applicatie heeft de voorkeur boven een aparte frontend en backend. Dit vermindert de complexiteit van de configuratie, communicatie en het onderhoud van de POC en sluit aan op de beperkte beschikbare tijd voor de ontwikkeling. De scheiding van verantwoordelijkheden vindt plaats binnen de code, in plaats van via onafhankelijke services. Hiermee wordt invulling gegeven aan requirement NF-MA-04, waarin de scheiding van presentatie, integratie en data wordt vereist [@hanze2026applicatiekader, pp. 9-10].

De Brightspace-integratie is gescheiden van de applicatielogica. Gebruikersidentiteit, rollen en coursecontext worden verkregen via LTI 1.3 en vertaald naar het interne datamodel van de applicatie. Hierdoor kunnen de evenement- en registratieprocessen werken zonder direct afhankelijk te zijn van de specifieke structuur van Brightspace-responses. Dit maakt het ook mogelijk om te testen met gesimuleerde LTI-contextdata.

## Systeemcontext en componenten

Brightspace is het start punt voor studenten, docenten en regiseurs. De Sign-Up Tool is een externe web applicatie die gestart kan worden vanuit een link in een Brightspace course. De tool beheert evenementen, tijdslots en registraties en deze worden opgeslagen in de eigen database. 

![Systeemcontext en componenten van de Sign-Up Tool](assets/generated/architectuur_componenten.png){#fig:architectuur_componenten width=90%}

De Brightspace Engineers moeten de tool registreren en uitrollen voordat een geauthoriseerde gebruiker de corsporderende link kan toevoegen aan de course. Binnen de POC wordt elke evenment gecorrespondeert aan een course. De applicatie wordt niet binnen Brightspace geinstalleerd, deze draait onafhankelijk en wordt bijvoorkeur getoond binnen een Brightspace pagina [@d2lLtiAdvantage].

LTI 1.3 geeft de Sign-Up Tool informatie over de gebruiker die de applicatie opent, waaronder identiteit, role, course context. Echter geeft het niet informatie over alle studenten die geenrolled zijn in die course.  Zodra een docent of regisseur handmatig een student wil registreren, die de Sign-Up Tool nog niet heeft gebruikt, is de tool niet bekend met deze student. 
Om dit te ondersteunen kan de applicatie gebruik maken van Names and Roles Provisioning Services (NRPS). Dit is een additionele LTI service die het de tool toestaat om een lijst van studenten op te halen. Mits Brightspace hiervoor de correcte permissies geeft [@1edtechLtiImplementation].

Voor een eigen registratie door de studenten is NRPS niet nodig. Dit is relevant voor als docenten en regisseurs registratie gaan managen. De beschikbaarheid van de service binnen de Hanze omgeving van Brightspace moet nog geverifieerd worden.

De algemene Brightspace REST API is geen ondereel van het initiel ontwerp. Het is de verwachting dat de relevante integratie bereikt kan worden door LTI 1.3 en, waar nodig, NRPS. 

## Drielaagsarchitectuur

### Presentatielaag (frontend)

De presentatielaag bestaat uit Django templates, HTML, CSS en Brightspace UI Web Components. Pagina's worden gerendert door de server. Klein JavaScript modules behandelen de interactie die voordeel hebben van directe feedback, zoals de preview van het gegenereerde schema. De browser wordt niet vertrouwd om de registratie regels en permissies te beheren. 

De Sign-Up Tool wordt bij voorkeur geïntegreerd binnen de Brightspace-course via een iframe. deze weergave afhankelijk is van browser- en beveiligingsinstellingen en kan de applicatie indien nodig in een apart venster worden geopend. In beide gevallen blijft LTI 1.3 het integratiemechanisme. De werking van de geïntegreerde weergave moet nog binnen de Hanze-omgeving worden gevalideerd.

### Applicatielaag (backend)

De applicatie laag bevat de Django views, business services en de LTI integratie adapter. Views ontvangen requests en retourneren responses; de services implementeren de event configuratie, slot generatie, registratries, veranderingen, annuleringen en overrides door docenten of regisseurs. 

Authorisatie wordt door de server gecontroleerd voordat er toegang of veranderingen aan de data wordt gedaan. Wanneer een gebruiker de Sign-Up Tool vanuit Brightspace opent, ontvangt de LTI-adapter informatie over de gebruiker, diens rol en de coursecontext. De adapter valideert deze gegevens, waarna de applicatie controleert of de gebruiker en course al bekend zijn in de lokale database. Indien nodig worden deze aangemaakt. Bij volgende bezoeken worden de bestaande gegevens hergebruikt.

### Datalaag

PostgreSQL bewaart courses, gebruikers, evenementen, beschikbaarheids periodes, tijdslots en individuele registraties. Django modelen en database regels bewaken relaties en voorkomen duplicate registraties. De entiteiten en regels worden vast gelegd in het datamodel, zie hoofdstuk 7. 

Registraties en tijdslotwijzigingen maken gebruik van atomaire databasetransacties. Zodra de capaciteit is gechecked en geupdate, wordt de relevante tijdslot record elocked, hiermee kan een student met een gelijktijdig request niet de maximum capaciteit overschrijven. PostgreSQL is belangrijk voor deze verificatie, SQLite heeft niet een vergelijkbare `SELECT FOR UPDATE` querry [@djangoDocumentation].

## Brightspace- en LTI-integratie

LTI 1.3 is het voorgestelde integratie protocole. De basis integratoe bestaat uit drie configuratie stapppen in Brightspace: tool registratie, deployment, creatie van een course link [@d2lLtiAdvantage].

Een gebruiker opent de link en Brightspace initieert een OpenID Connect. De Sign-Up Tool ontvangt via LTI 1.3 een digitaal ondertekend identiteitstoken. De applicatie controleert of het token afkomstig is van de juiste Brightspace-omgeving, bedoeld is voor de Sign-Up Tool en bij een geldige LTI-koppeling hoort. Daarnaast wordt gecontroleerd of het token nog geldig is en niet opnieuw wordt gebruikt. Pas na deze controles wordt de ontvangen informatie vertrouwd [@1edtechLtiImplementation].

![LTI 1.3 launch en applicatie toegang](assets/generated/lti_launch_sequence.png){#fig:lti_launch_sequence width=95%}

Voor lokale ontwikkeling kan een gesimuleerde LTI-omgeving gebruikt worden om het starten van de Sign-Up Tool vanuit Brightspace na te bootsen. Hierbij worden digitaal ondertekende testgegevens verstuurd, waarmee de authenticatie en integratie getest kunnen worden. Lokale test data mag in een echte deploy nooit worden gezien als een echt bewijs van indentiteit. Daarmee demonstreert dit dus ook niet competabilleit binnen de Hanze omgeving. 

De Sign-Up Tool wordt bij voorkeur binnen de Brightspace-course weergegeven via een iframe. Hiervoor moet rekening worden gehouden met browserbeperkingen, sessiebeheer en beveiligingsinstellingen. Tijdens de realisatie wordt onderzocht en getest hoe deze geïntegreerde weergave met LTI 1.3 kan worden gerealiseerd.

Wanneer een ingebedde weergave niet mogelijk blijkt, kan het openen van de applicatie in een apart venster als alternatief worden gebruikt. De werking binnen de Hanze Brightspace-omgeving moet tijdens de POC worden gevalideerd.

## Authenticatie, autorisatie en beveiliging

Studenten, docenten en regisseurs gebruiken een gevalideerde LTI indentiteit geleverd door Brightspace. Binnen de applicatie worden deze rollen vertaalt naar 2 fucntionele rollen voor de applicatie: studenten en medewerkers. Medewerkers bestaan hier uit docenten en regisseurs, functioneel kent de apllicatie geen onderscheidt hierin. 

Brightspace geeft via LTI 1.3 de rollen van de gebruiker door aan de Sign-Up Tool. Binnen Brightspace worden de rollen vertaald naar gestandaardiseerde LTI-rollen. De Sign-Up Tool vertaalt deze vervolgens naar de eigen applicatierollen Student en Medewerker (NF-AUT-02).

De roltoewijzing binnen Brightspace wordt beheerd door de Brightspace-beheerders. Tijdens de integratie wordt gecontroleerd of de ontvangen rollen overeenkomen met de verwachte rollen en of de applicatie de juiste rechten toekent.

De toegang tot een evenement is gecontroleerd tegen de geauthenticeerde course context. Studenten zien de eigen registratie, maar niet die van andere deelnemers. Medewerkers beheren het evenement en zien deelnemers binnen hun geauthoriseerde course. 

De backend handhaaft de openings en sluitingsdata, annuleringsdeadlines, capaciteitslimiten en voorkomt dubbele registraties. Het veranderen van een tijdslot behoudt de orginele registratie bij een niet succesvolle verandering. Medewerkers kunnen de capaciteit overschreiden, na een expliciete bevestiging. 

Persoonsgegevens worden alleen verwerkt indien deze nodig zijn voor de planning of de registratie. De beoordelingen worden niet in de applicatie geregistreerd. Tijdens het bouwen en testen maakt de applicatie gebruik van fictieve data. Echte data wordt pas gebruikt nadat er een privacy assesment heeft plaats gevonden (NF-PS-01, NF-PS-02, NF-PS-03, NF-PS-05). Https, server-side authorisatie, CSRF-tokens, security headers zijn onderdeel van de beoogde implementatie. 

## Open technische punten

TO DO: is dit hoofdstuk nodig? deze voelt nog beetje vaag. 

De volgende zaken staan nog open of zijn niet bekend:

- Beschikbaarheid Brightspace test omgeving. 
- De exacte Hanze rol mapping en de set van user claim die gedeelt worden.
- Het werkelijke gedrag van iframe, CSP en sessies gedrag binnen Hanze Brightspace.

Deze punten worden verder onderzocht tijdens de implementatie. 

