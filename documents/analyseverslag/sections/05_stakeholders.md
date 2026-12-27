# Stakeholders {#sec:stakeholders}

## Inleiding

Dit hoofdstuk identificeert de stakeholders van het Sign-Up Tool-project en hun relevantie voor het onderzoek en het ontwerpproces. De analyse is gebaseerd op de oorspronkelijke opdracht, de huidige situatie en de stakeholderinterviews.

De stakeholderanalyse beoordeelt de stakeholders op basis van hun invloed op het project en hun interesse in de uitkomst. Hiervoor maken we gebruik van de invloed-interessematrix van Mendelow [@mendelow1981; @pmi2021].

De Sign-Up Tool raakt verschillende organisatorische lagen. Naast de directe eindgebruikers binnen Verpleegkunde zijn ook businessarchitectuur, platformintegratie, informatiemanagement, privacy en security relevant. Beslissingen zijn daarom niet uitsluitend gebaseerd op de functionele eisen van eindgebruikers. De oplossing moet ook voldoen aan Hanzebrede architectuurprincipes, technische standaarden en organisatorische randvoorwaarden [@hanze2026applicatiekader, pp. 5-6].

Het doel van deze analyse is:

- Het identificeren van de stakeholders.
- Het inzichtelijk maken van hun belangen en verantwoordelijkheden.
- Het vaststellen hoe zij bij het verdere project betrokken moeten worden.

Het resultaat vormt de basis voor de requirementsanalyse en de vergelijking van mogelijke oplossingen.

## Overzicht stakeholders

De stakeholders in @tbl:stakeholder-overview zijn geïdentificeerd op basis van de oorspronkelijke opdracht, de huidige situatie en de stakeholderinterviews. Het overzicht omvat directe gebruikers, organisatorische en technische stakeholders en overige belanghebbenden.

| Stakeholder | Rol | Geïnterviewd | Relevantie |
|---|---|---|---|
| Regisseur | Bereidt registratiemomenten voor en coördineert deze | Ja | Belanghebbende bij het registratieproces |
| Docenten | Gebruiken deelnemersoverzichten bij de voorbereiding en uitvoering van assessments | Gedeeltelijk | Directe gebruikers |
| Studenten | Registreren zich voor evenementen | Nee | Directe gebruikers |
| IT-instructeur | Ondersteunt het gebruik van Brightspace | Ja | Kennis van de huidige werkwijze en technische beperkingen |
| CollabSpace | Projectbegeleiding en softwareontwikkeling | Deelgenomen aan interviews | Haalbaarheid, documentatie en overdraagbaarheid |
| Businessarchitectuur (BS&IT) | Stelt architectuurkaders vast | Ja | Standaarden, eigenaarschap en continuïteit |
| Informatiemanagement | Verbindt de behoeften van Verpleegkunde met Hanzebrede behoeften | Ja | Scope en herbruikbaarheid |
| Cloudengineer | Brengt technische kennis in | Ja | Technische uitvoerbaarheid en infrastructuur |
| Hanze Integratie Platform (HIP) | Ondersteunt technische integraties | Ja | Integratie en mogelijk technisch beheer |
| Privacy | Adviseert over de verwerking van persoonsgegevens | Ja | Privacyrequirements |
| Security | Adviseert over informatiebeveiliging en risico's | Ja | Securityrequirements |
| Functioneel beheer Brightspace | Adviseert over LMS-functionaliteit en integratiemogelijkheden | Ja | Toegang en integratie vanuit Brightspace |
| Webroom | Levert planningsgegevens | Nee | Informatiebron voor het registratieproces |
| Opleiding Verpleegkunde | Beoogde afnemer | Gedeeltelijk | Organisatorische context van de initiële gebruikers |
| Andere opleidingen | Mogelijke toekomstige afnemers | Nee | Mogelijke toekomstige gebruikersgroepen |

: Overzicht van stakeholders van het Sign-Up Tool-project {#tbl:stakeholder-overview}

## Geïnterviewde stakeholders

### Regisseur Verpleegkunde / Mirjam Veenstra

De regisseur van Verpleegkunde is een primaire stakeholder. Binnen het huidige proces vertaalt de regisseur de beschikbare planning naar registratiemomenten en bereidt deze voor in Brightspace.

Uit het interview (zie @sec:verpleegkunde) blijkt dat de regisseur behoefte heeft aan een gebruiksvriendelijker en beter herbruikbaar proces, waarbij zo min mogelijk afhankelijkheid van externe partijen bestaat.

Deze stakeholder heeft veel invloed op de functionele requirements, omdat de tool de voorbereiding van assessments ondersteunt.

### Docenten Verpleegkunde / Mirjam Veenstra

Docenten zijn directe gebruikers van de tool. Zij moeten kunnen zien welke studenten zich voor een assessment hebben geregistreerd. Ook hebben zij behoefte aan een overzicht van alle assessments binnen een vak of module. Momenteel bekijken docenten de afzonderlijke groepen binnen Brightspace om een volledige deelnemerslijst samen te stellen.

De docenten zijn niet als afzonderlijke groep geïnterviewd. Mevrouw Veenstra is naast regisseur ook docent binnen Verpleegkunde.

### BS&IT / Arno de Boer

Vanuit Business Support & IT (BS&IT) bestaat belangstelling voor de Sign-Up Tool als praktische usecase voor interne softwareontwikkeling binnen de Hanze. Hierbij spelen vragen over eigenaarschap, onderhoud en toepasselijke standaarden een rol (zie @sec:bsit).

Deze stakeholder heeft veel invloed op het project, omdat architectuurprincipes, technische standaarden en organisatorische randvoorwaarden mede de oplossingsrichting bepalen. Daarnaast bestaat interesse in de ervaringen die dit project oplevert voor toekomstige interne softwareontwikkeling.

### IT-instructeur / Jos Ensing

De IT-instructeur heeft kennis van de huidige werkwijze en de manier waarop Verpleegkunde de groepsfunctionaliteit van Brightspace inzet voor assessmentregistratie. Dit perspectief verbindt de functionele behoeften met de beperkingen van het huidige LMS.

Deze stakeholder benoemt ook de privacyrisico's van de huidige werkwijze. Studenten kunnen momenteel zien wie zich voor andere tijdslots heeft geregistreerd.

### Brightspace / Maurits Hoogerwerf

De Sign-Up Tool moet toegankelijk zijn vanuit Brightspace. Met de functioneel beheerder van Brightspace is onderzocht in hoeverre bestaande functionaliteit en integratiemogelijkheden de usecase kunnen ondersteunen (zie @sec:brightspace).

Deze stakeholder heeft veel invloed op de integratiemogelijkheden. Het functioneel beheer van Brightspace beheert de omgeving van waaruit studenten en docenten toegang krijgen tot de tool, maar is geen eigenaar van het registratieproces.

### HIP / Henk Hoekstra

Het Hanze Integratie Platform (HIP) is een mogelijke partij bij het toekomstige technische beheer van de applicatie. Tijdens het interview zijn integratie, onderhoudbaarheid en technisch eigenaarschap besproken (zie @sec:hip).

Het HIP heeft invloed op de technische integratie en onderhoudbaarheid van de applicatie, zeker bij eventuele productie-inzet.

### Informatiemanagement / Ronald Steenstra

Voor informatiemanagement is het van belang dat de Sign-Up Tool waar mogelijk breder inzetbaar is dan alleen binnen Verpleegkunde. Dit perspectief is relevant voor de scope, herbruikbaarheid, aansluiting op bestaande processen en mogelijke implementatie.

De invloed van deze stakeholder neemt toe wanneer andere opleidingen de oplossing ook gaan gebruiken (zie @sec:technische-kaders).

### Cloudengineering / Nils van der Deen

Tijdens het interview over de technische kaders heeft de cloudengineer vanuit een technisch perspectief bijgedragen aan het onderzoek (zie @sec:technische-kaders). Dit perspectief is relevant voor de technische uitvoerbaarheid en de aansluiting op de bestaande ICT-omgeving.

### Privacy / Wouter Knevelbaard

Privacyrequirements bepalen mede welke oplossingen geschikt zijn. De huidige werkwijze brengt privacyrisico's met zich mee die de nieuwe oplossing moet beperken.

Deze stakeholder adviseert over de verwerking en bescherming van persoonsgegevens (zie @sec:privacy-security).

### Security / Arjen Sterenborg

De securitystakeholder adviseert over informatiebeveiliging en de risico's die samenhangen met het gebruik en beheer van de oplossing (zie @sec:privacy-security).

### CollabSpace / Cor Blom / Reijer van der Zande

Het project komt voort uit CollabSpace. Binnen de organisatie dient het project ook als praktische usecase om te onderzoeken hoe studenten software kunnen ontwikkelen voor de Hanze. CollabSpace heeft hierbij belang bij de haalbaarheid, educatieve waarde, documentatie en overdraagbaarheid van het project.

CollabSpace is geen eindgebruiker van de Sign-Up Tool, maar heeft veel invloed op de uitvoering en documentatie van het project.

## Niet-geïnterviewde stakeholders

### Studenten

Studenten zijn niet rechtstreeks geïnterviewd. Dit vormt een beperking van het onderzoek, omdat zij primaire eindgebruikers zijn.

Hun behoeften zijn voornamelijk afgeleid uit gesprekken met andere stakeholders. Deze leiden tot requirements op het gebied van duidelijkheid, privacy en eenvoudige registratiemogelijkheden. Een evaluatie met studenten kan later meer inzicht geven in hun gebruikerservaring.

### Bredere groep docenten

Een bredere groep docenten is niet geïnterviewd. Het interview met Verpleegkunde geeft inzicht in het perspectief van de regisseur en docenten. Aanvullende evaluatie met docenten kan helpen om de bruikbaarheid van de oplossing verder te beoordelen.

### Andere opleidingen

De Sign-Up Tool richt zich in eerste instantie op het gebruik binnen Verpleegkunde. Waar mogelijk houden we de requirements generiek, zodat de oplossing niet onnodig beperkt blijft tot deze opleiding.

De behoeften van andere opleidingen zijn binnen dit project niet afzonderlijk onderzocht.

### Webroom

Verpleegkunde gebruikt planningsgegevens uit Webroom, zoals datum, tijd, lokaal en docent. Het onderzoek is gebaseerd op informatie hierover uit het interview met Verpleegkunde.

Een eventuele integratie tussen het planningssysteem en de Sign-Up Tool valt buiten de huidige scope.

### Toekomstige technische eigenaar

Het is nog niet vastgesteld waar het technische eigenaarschap en beheer van de applicatie worden belegd bij eventuele productie-inzet.

### Leveranciers van bestaande oplossingen

Tijdens de stakeholderanalyse zijn externe leveranciers niet rechtstreeks geïnterviewd. De analyse richt zich voornamelijk op de interne behoeften en randvoorwaarden van de Hanze. Leveranciers kunnen relevant worden bij de verdere beoordeling en implementatie van een bestaande oplossing.

## Stakeholderrelaties

De Sign-Up Tool vereist samenwerking tussen onderwijskundige, organisatorische en technische stakeholders.

De opleiding Verpleegkunde vertegenwoordigt de functionele behoeften van de initiële gebruikers. De regisseur en docenten brengen de praktische werkwijze in kaart, terwijl de behoeften van studenten voornamelijk indirect zijn vastgesteld.

BS&IT brengt de organisatorische en architectuurkaders in. Daarnaast bestaat belangstelling voor de ervaringen met interne softwareontwikkeling die het project kan opleveren.

Het HIP levert kennis over technische integraties en koppelingen tussen systemen binnen de Hanze.

Brightspace vormt de omgeving van waaruit studenten en docenten toegang krijgen tot de tool. De beschikbare integratiemechanismen en authenticatiemogelijkheden hebben invloed op de technische oplossingsrichting.

De privacy- en securitystakeholders adviseren over persoonsgegevens, toegangsbeheer en informatiebeveiliging. Deze randvoorwaarden hebben invloed op zowel de functionele als de technische requirements.

## Stakeholderanalyse

De Mendelow-matrix in @fig:mendelow_matrix groepeert stakeholders op basis van hun invloed en interesse in het project. De classificatie is gebaseerd op de interviews en een inschatting van de belangen van de betrokken stakeholders.

@tbl:mendelow-explanation geeft per kwadrant de onderbouwing en de bijbehorende communicatiestrategie weer.

![Mendelow-matrix voor de stakeholders van de Sign-Up Tool](assets/generated/mendelow_matrix.png){#fig:mendelow_matrix width=90%}

| Kwadrant | Stakeholders | Onderbouwing | Communicatie |
|---|---|---|---|
| Manage | Regisseur, BS&IT, Informatiemanagement, Privacy, Security, Brightspace, IT-instructeur, CollabSpace | Deze stakeholders hebben veel invloed op de requirements, haalbaarheid en integratie. Daarnaast hebben zij belang bij de uitkomst van het project. | Regelmatige afstemming en toetsing van requirements en ontwerp. |
| Tevreden houden | Technisch beheerder, HIP | Deze stakeholders hebben invloed op de integratie en onderhoudbaarheid, ook wanneer zij niet betrokken zijn bij het dagelijkse gebruik. | Betrekken bij overdracht en afstemming over verantwoordelijkheden. |
| Informeren | Docenten, andere opleidingen | Deze stakeholders hebben belang bij de functionaliteit en bruikbaarheid, maar hebben binnen het huidige project beperkte directe invloed. | Informeren over de voortgang en betrekken bij evaluatiemomenten. |
| Monitor | Webroom, studenten | Webroom vormt een operationele afhankelijkheid. Studenten zijn eindgebruikers, maar hebben binnen het afstudeerproject beperkte directe invloed en worden niet als groep actief betrokken. | Afhankelijkheden en gebruikersbehoeften volgen via de betrokken stakeholders. |

: Onderbouwing Mendelow-matrix {#tbl:mendelow-explanation}

## Governance en eigenaarschap

Een van de openstaande vragen is waar het eigenaarschap en onderhoud van de applicatie worden belegd bij eventuele productie-inzet. De opleiding Verpleegkunde vertegenwoordigt de functionele behoeften, terwijl BS&IT de organisatorische en architectuurkaders bewaakt. Het HIP en CollabSpace zijn genoemd als mogelijke betrokken partijen bij het technische beheer. Over de uiteindelijke verdeling van verantwoordelijkheden zijn nog geen definitieve afspraken gemaakt.

## Beperkingen van de stakeholderanalyse

De stakeholderanalyse geeft inzicht in de organisatorische en technische omgeving van het project, maar kent enkele beperkingen.

Niet alle stakeholders zijn rechtstreeks geïnterviewd. Sommige belangen en behoeften zijn afgeleid uit gesprekken met andere stakeholders die bij het proces betrokken zijn.

Daarnaast richt het onderzoek zich op de usecase binnen Verpleegkunde. Hoewel de requirements waar mogelijk rekening houden met bredere inzetbaarheid, zijn andere opleidingen niet afzonderlijk onderzocht.

Ook lopen de discussies over eigenaarschap en onderhoud van intern ontwikkelde applicaties nog. De mogelijke verdeling van deze verantwoordelijkheden is daarom niet definitief.

Ondanks deze beperkingen vormt de verzamelde informatie een basis voor het opstellen van de requirements en het evalueren van de mogelijke oplossingen.

## Conclusie

De stakeholderanalyse laat zien dat het Sign-Up Tool-project verder gaat dan het aanbieden van registratiefunctionaliteit. Het vereist afstemming tussen verschillende onderdelen van de Hanze.

Verpleegkunde vertegenwoordigt de functionele behoeften. BS&IT, HIP, functioneel beheer Brightspace en de privacy- en securitystakeholders brengen de organisatorische en technische randvoorwaarden in.

Deze perspectieven vormen de basis voor de requirementsanalyse.