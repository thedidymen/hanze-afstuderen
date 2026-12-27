# Requirements {#sec:requirements}

## Inleiding

Dit hoofdstuk stelt de requirements van de Sign-Up Tool vast. De requirements beschrijven welke functionaliteit de toekomstige oplossing moet ondersteunen en aan welke kwaliteitseisen deze moet voldoen. De keuze voor een oplossingsrichting vindt plaats in de volgende hoofdstukken.

De requirements zijn gebaseerd op de analyse van de huidige situatie, de stakeholderanalyse en de interviewtranscripties. De initiële usecase betreft het registratieproces voor praktijkassessments binnen Verpleegkunde. Waar mogelijk houden we rekening met bredere inzetbaarheid binnen de Hanze.

## Verkrijgen van requirements

De requirements zijn afgeleid uit de stakeholderinterviews en de projectdocumenten. De interviews geven inzicht in de huidige problemen, gebruikersbehoeften, organisatorische beperkingen en risico's. Deze bevindingen zijn vertaald naar requirements.

De requirements zijn geen letterlijke weergave van de stakeholdergesprekken. Een opmerking dat studenten momenteel kunnen zien wie zich voor een tijdslot heeft geregistreerd, vertaalt zich bijvoorbeeld naar een privacyrequirement: studenten mogen alleen hun eigen registratie en de algemene beschikbaarheid van tijdslots zien.

Voor de requirementsanalyse zijn de volgende interviews gebruikt:

- Verpleegkunde-interview (VI), 2 maart 2026, zie @sec:verpleegkunde.
- BS&IT-interview (BII), 2 maart 2026, zie @sec:bsit.
- Technische Kaders-interview (TKI), 20 april 2026, zie @sec:technische-kaders.
- Privacy & Security-interview (PSI), 13 april 2026, zie @sec:privacy-security.
- HIP-interview (HI), 11 mei 2026, zie @sec:hip.
- Brightspace-interview (BI), 1 juni 2026, zie @sec:brightspace.

## Scope en aannames

De scope van de requirements betreft het registratieproces voor tijdslotgebonden onderwijsactiviteiten, zoals praktijkassessments, herkansingen en workshops waarbij studenten een specifiek moment moeten reserveren.

De oplossing moet het registratieproces van Verpleegkunde ondersteunen, zonder de mogelijkheden voor breder gebruik binnen de Hanze onnodig te beperken.

Binnen dit hoofdstuk gelden de volgende aannames:

- Brightspace blijft de hoofdapplicatie waarin studenten en docenten binnen een course werken.
- De Sign-Up Tool ondersteunt het voorbereiden en beheren van registratiemomenten, maar geen verwerking van cijfers of resultaten.
- De beoogde oplossing ondersteunt het registratieproces zonder integratie met externe plannings- en administratiesystemen.
- Requirements voor toekomstige koppelingen zijn opgenomen, maar vallen buiten de huidige projectscope.

## Gebruikersgroepen en rollen

De volgende gebruikersgroepen en rollen worden gebruikt in de requirements. Deze rollen zijn niet hetzelfde als de organisatorische stakeholders. Ze beschrijven hoe gebruikers met het systeem omgaan en welke verantwoordelijkheden zij hebben. @tbl:roles geeft deze rollen weer.

| Rol | Beschrijving |
|---|---|
| Student | Registreert zich voor een evenement en kan de eigen registratie bekijken |
| Docent | Gebruikt het deelnemersoverzicht ter voorbereiding op en tijdens de uitvoering van assessments |
| Regisseur | Bereidt evenementen en registratiemomenten voor |
| Functioneel manager | Ondersteunt het functionele beheer van de applicatie |
| Technisch manager | Onderhoudt de applicatie en biedt technische ondersteuning |
| Brightspace-engineer | Ondersteunt de Brightspace-integratie |
| Privacy & Security | Beoordeelt de verwerking van persoonsgegevens, toegangsrechten en logging |

: Overzicht van gebruikersgroepen en rollen {#tbl:roles}

## Requirements

De requirements zijn onderverdeeld in functionele en niet-functionele requirements.

De functionele requirements (FN) beschrijven het gedrag en de mogelijkheden van de Sign-Up Tool. Denk hierbij aan het aanmaken van evenementen, het registreren voor tijdslots en het genereren van deelnemersoverzichten. De requirements zijn gegroepeerd op basis van de workflow die zij ondersteunen.

De niet-functionele requirements (NF) beschrijven de beperkingen en kwaliteitseisen waarbinnen de functionaliteit moet werken. Deze hebben betrekking op privacy, security, onderhoudbaarheid, integratie, authenticatie, autorisatie, betrouwbaarheid en data-integriteit.

Elke requirement bevat een beschrijving, een bronverwijzing, de relevante stakeholders en een toelichting.

## Functionele requirements

### Evenement- en tijdslotmanagement (ETM)

#### FN-ETM-01 - Evenementen aanmaken

Requirements: Geautoriseerde medewerkers kunnen evenementen aanmaken.  
Bron: VI: ~1-4 min.  
Stakeholders: Regisseur, docenten, functioneel manager, studenten.  
Uitleg: In het huidige proces maken medewerkers handmatig Brightspace-groepen aan voor elk registratiemoment. De nieuwe oplossing moet het aanmaken van evenementen rechtstreeks ondersteunen.

#### FN-ETM-02 - Vastleggen van metadata

Requirements: Medewerkers kunnen basisinformatie vastleggen: naam, datum, tijd, locatie, docent en course of module.  
Bron: VI: ~2 min, ~10 min.  
Stakeholders: Regisseur, docenten, functioneel manager, studenten.  
Uitleg: In de huidige werkwijze leggen medewerkers de datum, tijd en locatie vast in de groepsnaam. De oplossing moet deze informatie als gestructureerde gegevens vastleggen.

#### FN-ETM-03 - Gereserveerde tijd opdelen in tijdslots

Requirements: Medewerkers kunnen de gereserveerde tijd opdelen in meerdere registratiemomenten.  
Bron: VI: ~10 min, BI: ~6-8 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Het registratieproces vereist niet alleen het vastleggen van de beschikbare tijd, maar ook het opdelen ervan in registratiemomenten.

#### FN-ETM-04 - Capaciteit van tijdslots

Requirements: Medewerkers kunnen binnen een evenement de capaciteit van tijdslots bepalen. De oplossing ondersteunt zowel tijdslots voor individuele studenten als tijdslots voor meerdere studenten.  
Bron: VI: ~0-3 min, BI: ~6 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Binnen het huidige systeem is de capaciteit van registratiemomenten beperkt flexibel in te richten. Verschillende assessments kunnen een andere groepsgrootte vereisen. Medewerkers moeten daarom de capaciteit per evenement kunnen instellen, zonder dit voor ieder afzonderlijk tijdslot te hoeven doen.

#### FN-ETM-06 - Pauzes markeren als niet-registreerbaar

Requirements: Docenten kunnen pauzes inplannen. Tijdens deze momenten kunnen studenten zich niet registreren.  
Bron: VI: ~8 min, BI: ~7 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Assessmentblokken kunnen meerdere uren duren. Docenten moeten daarom pauzes kunnen inplannen.

#### FN-ETM-07 - Registratie heeft een openings- en sluitingstijd

Requirements: Medewerkers kunnen vooraf instellen wanneer de registratie opent en sluit.  
Bron: VI: ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Tijdens het interview is expliciet gevraagd om de registratie op een vooraf bepaald tijdstip te kunnen sluiten.

#### FN-ETM-08 - Registratie heeft een annuleringsdeadline

Requirements: Medewerkers kunnen een annuleringsdeadline instellen die losstaat van de registratiedeadline (FN-SR-02).  
Bron: VI: ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Studenten mogen zich registreren tot de registratiedeadline, maar kunnen niet meer annuleren na de annuleringsdeadline.

#### FN-ETM-09 - Tijdslotstatus tonen

Requirements: De status van een tijdslot moet zichtbaar zijn: beschikbaar, gedeeltelijk beschikbaar, vol of niet beschikbaar.  
Bron: VI: ~0 min, ~3 min, ~6 min, HI: ~21 min, BI: ~10-11 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security.  
Uitleg: Studenten en docenten moeten kunnen zien of een tijdslot nog beschikbaar is en hoeveel plaatsen er beschikbaar zijn.

#### FN-ETM-10 - Tijdslots genereren op basis van geïmporteerde planningsgegevens

Requirements: Het systeem kan tijdslots genereren op basis van gestructureerde planningsgegevens, bijvoorbeeld uit een Excel-bestand, wanneer een directe integratie niet beschikbaar of mogelijk is.  
Bron: VI: ~3 min, ~10 min.  
Stakeholders: Regisseur, functioneel manager, docenten.  
Uitleg: Het huidige proces begint met het ontvangen van planningsgegevens in Excel. Het importeren van deze gegevens vermindert het aantal handmatige stappen.

#### FN-ETM-11 - Terugkerende of herbruikbare evenementstructuren

Requirements: Medewerkers kunnen eerdere evenementen hergebruiken, kopiëren of opnieuw aanmaken voor nieuwe studiejaren.  
Bron: VI: ~1 min, ~12-14 min.  
Stakeholders: Regisseur, docenten, functioneel manager.  
Uitleg: Evenementen vinden regelmatig opnieuw plaats. Hergebruik vermindert het aantal handmatige stappen.

#### FN-ETM-12 - Rollende vrijgave van tijdslots

Requirements: Het systeem ondersteunt een rollende vrijgave van tijdslots, zodat zo min mogelijk gaten in het rooster van de docent ontstaan.  
Bron: VI: ~16 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Een rollende vrijgave kan een efficiëntere verdeling van registraties over de beschikbare tijdslots ondersteunen. Dit is geen kernrequirement.

### Studentregistratie

#### FN-SR-01 - Registreren voor een tijdslot

Requirements: Studenten kunnen zich registreren voor een tijdslot.  
Bron: VI: ~0 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Zelfregistratie vormt een belangrijk onderdeel van het registratieproces en vervangt de huidige registratie via Brightspace-groepen.

#### FN-SR-02 - Annuleren binnen de annuleringsregels

Requirements: Studenten kunnen hun registratie annuleren tot de ingestelde annuleringsdeadline. Na deze deadline is zelfstandig annuleren niet meer mogelijk (FN-ETM-08).  
Bron: VI: ~0 min, ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Studenten moeten een onbedoelde registratie kunnen annuleren. Na de annuleringsdeadline geldt een gemist assessmentmoment als een gemiste kans.

#### FN-SR-04 - Registratie wijzigen

Requirements: Studenten kunnen hun bestaande registratie rechtstreeks wijzigen naar een ander beschikbaar tijdslot zolang de registratieperiode open is, zonder eerst hun registratie te hoeven annuleren. Dit is ook mogelijk nadat de annuleringsdeadline is verstreken.  
Bron: VI: ~0 min, ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Binnen de gestelde regels is het wijzigen van een tijdslot toegestaan.

#### FN-SR-05 - Eigen registratie bekijken

Requirements: Studenten kunnen hun eigen registratie bekijken.  
Bron: VI: ~3 min, ~6 min, PSI: ~4 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security.  
Uitleg: Studenten moeten kunnen controleren voor welk tijdslot zij zich hebben geregistreerd.

#### FN-SR-07 - Evenementen alleen zichtbaar wanneer relevant

Requirements: Studenten kunnen alleen evenementen bekijken die relevant zijn voor de courses of modules die zij volgen.  
Bron: VI: ~14 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Studenten moeten alleen relevante evenementen kunnen zien. Dit ondersteunt ook eventuele bredere inzetbaarheid binnen de Hanze.

#### FN-SR-08 - Notitie of opmerking van studenten

Requirements: Studenten kunnen een opmerking achterlaten als de docent of regisseur deze functie heeft ingeschakeld.  
Bron: VI: ~4 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Het huidige systeem ondersteunt geen opmerkingen bij registraties. De behoefte moet worden gevalideerd voordat deze functionaliteit wordt gerealiseerd.

#### FN-SR-09 - Eén actieve registratie per student per evenement

Requirements: Studenten kunnen maximaal één actieve registratie per evenement hebben.  
Bron: VI: ~0-3 min, ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Meerdere gelijktijdige registraties voor hetzelfde evenement kunnen leiden tot onnodige bezetting van tijdslots en verstoring van de planning.

### Overzichten voor docenten en regisseurs

#### FN-DRO-02 - Groepsindelingsoverzicht per tijdslot

Requirements: De tool biedt een overzicht van alle tijdslots, inclusief geregistreerde studenten en resterende capaciteit.  
Bron: VI: ~3-6 min, ~13-14 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Docenten moeten niet alleen over een deelnemerslijst beschikken, maar ook weten welke studenten op welk moment komen.

#### FN-DRO-03 - Evenementbeschrijving

Requirements: De tool biedt ruimte voor voorbereidingsinformatie voor studenten, zoals informatie over de activiteit, eisen of andere statusinformatie.  
Bron: VI: ~3-4 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Voorbereidingsinstructies helpen studenten te begrijpen wat er van hen wordt verwacht voordat het assessment begint.

#### FN-DRO-04 - Een evenement instellen

Requirements: De regisseur, functioneel manager of docent kan zonder technische hulp een evenement opzetten.  
Bron: VI: ~4-6 min.  
Stakeholders: Regisseur, docenten.  
Uitleg: Medewerkers moeten zelfstandig evenementen kunnen opzetten, zonder afhankelijk te zijn van technische ondersteuning.

#### FN-DRO-05 - Overzicht van alle deelnemers aan een evenement

Requirements: Geautoriseerde docenten kunnen alle geregistreerde deelnemers van een evenement inzien wanneer zij betrokken zijn bij de uitvoering ervan, ook als deze studenten normaal gesproken door een andere docent worden begeleid.  
Bron: VI: ~1 min, ~3-4 min, ~6 min, PSI: ~4 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security.  
Uitleg: Uit het interview met Verpleegkunde blijkt dat docenten ook assessments afnemen bij studenten van collega's. Het deelnemersoverzicht moet daarom gebaseerd zijn op het betreffende evenement en niet beperkt zijn tot studenten die een docent zelf begeleidt. De toegang tot dit overzicht blijft beperkt tot geautoriseerde medewerkers.

#### FN-DRO-07 - Studenten handmatig registreren

Requirements: Docenten en regisseurs kunnen een student handmatig registreren voor een evenement of tijdslot.  
Bron: VI: ~12-14 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security.  
Uitleg: Handmatige registratie ondersteunt uitzonderlijke situaties waarin zelfregistratie niet toereikend is.

#### FN-DRO-08 - Studenten in bulk registreren

Requirements: Medewerkers kunnen meerdere studenten tegelijk registreren.  
Bron: VI: ~3 min, ~10 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Bulksgewijze registratie vermindert het aantal handmatige handelingen.

#### FN-DRO-09 - Evenementen bewerken en verwijderen

Requirements: Medewerkers kunnen evenementen bewerken en verwijderen, met waarborgen voor bestaande registraties.  
Bron: Afgeleid van FN-ETM-01 en FN-SR-01.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Bij het bewerken of verwijderen van een evenement moet de oplossing rekening houden met bestaande registraties.

#### FN-DRO-10 - Evenementstatus beheren

Requirements: Regisseurs en docenten kunnen de status van een evenement wijzigen, bijvoorbeeld naar concept, open, gesloten of gearchiveerd.  
Bron: VI: ~15 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Expliciete statussen maken duidelijk in welke fase een evenement zich bevindt.

### Exports

#### FN-EXP-01 - Deelnemerslijst genereren

Requirements: Docenten en regisseurs kunnen deelnemerslijsten genereren en filteren op evenement, datum, tijdslot en docent.  
Bron: VI: ~1 min, ~3-4 min, ~13-14 min.  
Stakeholders: Regisseur, docenten.  
Uitleg: Docenten hebben deelnemerslijsten nodig voor de voorbereiding en uitvoering van evenementen. Zij moeten kunnen zien wie op welk moment komt.

#### FN-EXP-03 - Export of afdrukbare versie ondersteunen

Requirements: Medewerkers kunnen een deelnemerslijst exporteren of een afdrukbare versie genereren.  
Bron: VI: ~1 min, ~3-4 min, ~10 min.  
Stakeholders: Regisseur, docenten.  
Uitleg: De huidige werkwijze maakt gebruik van Excel en handmatig samengestelde lijsten. Een export of afdrukbare versie maakt het mogelijk om de planning buiten de tool te gebruiken.

#### FN-EXP-04 - Gegevensexport beperken tot het minimum

Requirements: Geëxporteerde gegevens bevatten alle noodzakelijke informatie voor het beoogde gebruik, maar geen overbodige gegevens.  
Bron: VI: ~2 min, PSI: ~8 min, ~32-33 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: De deelnemerslijst bevat persoonsgegevens van studenten. De export moet daarom beperkt blijven tot de noodzakelijke gegevens.

### Configuratie

#### FN-CON-01 - Koppelen aan programma- en coursecontext

Requirements: Medewerkers kunnen evenementen koppelen aan een programma, course, klas of andere relevante context.  
Bron: VI: ~14 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Studenten mogen alleen toegang krijgen tot relevante evenementen. De oplossing moet een logische scheiding tussen programma's ondersteunen.

#### FN-CON-02 - Evenementen hebben standaardinstellingen

Requirements: Een evenement heeft configureerbare standaardinstellingen, zoals tijdslotlengte, capaciteit, annuleringsdeadline en zichtbaarheid.  
Bron: VI: ~10-16 min.  
Stakeholders: Regisseur, docenten.  
Uitleg: Het opzetten van evenementen is een terugkerende taak. Het instellen van standaardwaarden vermindert het aantal handmatige handelingen.

#### FN-CON-04 - Generiek gebruik van de tool ondersteunen

Requirements: De tool ondersteunt ook registratieprocessen bij andere opleidingen binnen de Hanze.  
Bron: VI: ~2 min, PSI: ~8 min, ~32-33 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Bij het opstellen van de requirements wordt waar mogelijk rekening gehouden met generieke inzetbaarheid. De toepassing bij andere opleidingen wordt binnen dit project niet verder uitgewerkt of gevalideerd.

#### FN-CON-05 - Evenementen beperken tot groepen of selecties

Requirements: Medewerkers kunnen de beschikbaarheid van een evenement beperken tot specifieke groepen of selecties van studenten binnen een course.  
Bron: VI: ~14 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: Hiermee kunnen medewerkers evenementen aanbieden aan een deel van de studenten binnen een course, zonder deze beschikbaar te stellen aan alle studenten.

## Niet-functionele requirements

### Privacy en security

#### NF-PS-01 - Dataminimalisatie

Requirements: De tool vraagt uitsluitend gegevens op en verwerkt uitsluitend gegevens die noodzakelijk zijn voor het registratieproces.  
Bron: VI: ~2-3 min, PSI: ~8 min, ~32-33 min.  
Stakeholders: Docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Dataminimalisatie vermindert privacy- en securityrisico's.

#### NF-PS-02 - Alleen eigen registratie zichtbaar

Requirements: Studenten kunnen alleen hun eigen registratie inzien. De identiteit en registratiegegevens van andere studenten zijn niet zichtbaar.  
Bron: VI: ~2 min, ~6 min, PSI: ~4-8 min, HI: ~21 min.  
Stakeholders: Docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Binnen de huidige werkwijze kunnen studenten de registratiegegevens van andere studenten inzien. Dit vormt een privacyrisico.

#### NF-PS-03 - Registratie zonder beoordelingsgegevens

Requirements: De tool kan worden ingericht en gebruikt voor het registratieproces zonder cijfers of resultaten te verzamelen, op te slaan of uit te wisselen.  
Bron: PSI: ~4-8 min, HI: ~19-21 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Beoordeling vindt plaats binnen de bestaande applicaties en maakt geen onderdeel uit van de Sign-Up Tool.

#### NF-PS-04 - Gegevensstromen documenteren

Requirements: De voor het registratieproces relevante persoonsgegevensstromen moeten worden gedocumenteerd, inclusief de gegevensuitwisseling met andere systemen en partijen.  
Bron: PSI: ~8 min, ~32-33 min.  
Stakeholders: Privacy & security, BS&IT, functioneel management, technisch management.  
Uitleg: Hiermee wordt inzichtelijk welke persoonsgegevens worden verwerkt en uitgewisseld.

#### NF-PS-05 - Privacyquickscan

Requirements: Het project moet een privacyquickscan uitvoeren.  
Bron: PSI: ~32-33 min.  
Stakeholders: Privacy & security, BS&IT, Verpleegkunde.  
Uitleg: De privacyquickscan moet plaatsvinden voordat de tool echte persoonsgegevens verwerkt.

#### NF-PS-06 - Verwerkersovereenkomst met externe partij

Requirements: Als een externe partij namens de Hanze optreedt als verwerker van persoonsgegevens, moet een verwerkersovereenkomst worden opgesteld.  
Bron: PSI: ~8 min, ~32 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: De verwerkersovereenkomst legt afspraken over de verwerking en bescherming van persoonsgegevens vast in het kader van de Algemene verordening gegevensbescherming (AVG).

#### NF-PS-07 - Security by design

Requirements: De Sign-Up Tool moet worden ontworpen volgens het security-by-designprincipe.  
Bron: PSI: ~10 min.  
Stakeholders: Privacy & security, functioneel manager, technisch manager.  
Uitleg: Security en privacy moeten gedurende het gehele ontwikkelproces worden meegenomen. De oplossing gebruikt daarbij veilige standaardinstellingen.

#### NF-PS-08 - Least privilege

Requirements: De tool geeft gebruikers uitsluitend de toegangsrechten die noodzakelijk zijn voor het uitvoeren van hun rol en taken.  
Bron: VI: ~4-6 min, PSI: ~10 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Verschillende rollen en taken vereisen verschillende toegangsrechten. Het least-privilegeprincipe beperkt privacy- en securityrisico's.

#### NF-PS-09 - Bewaar- en verwijderingsregels voor gegevens

Requirements: Er moet worden vastgelegd hoelang de Sign-Up Tool registratiegegevens bewaart en wanneer deze worden verwijderd of gearchiveerd.  
Bron: PSI: ~32-33 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Bewaar- en verwijderingsregels ondersteunen doelbinding en voorkomen dat persoonsgegevens onnodig worden bewaard.

### Onderhoudbaarheid

#### NF-MA-01 - Onderhoudbare en breed gedragen technologie

Requirements: Een maatwerkoplossing maakt gebruik van breed gedragen technologieën. Bij een Software as a Service-oplossing (SaaS) waarborgt de leverancier het technische onderhoud en de continuïteit van de oplossing.  
Bron: BII: ~6-8 min, TKI: ~7-9 min, HI: ~3-6 min.  
Stakeholders: BS&IT, technisch manager.  
Uitleg: Het gebruik van breed gedragen technologieën ondersteunt de overdraagbaarheid van de applicatie en beperkt de afhankelijkheid van specialistische kennis.

#### NF-MA-02 - Eigenaarschap en onderhoud

Requirements: Voordat de oplossing in productie wordt genomen, moet duidelijk zijn waar het eigenaarschap en onderhoud van de applicatie worden belegd.  
Bron: BII: ~2-5 min, HI: ~3-6 min.  
Stakeholders: BS&IT, HIP, technisch manager.  
Uitleg: BS&IT en HIP benoemen continuïteit, eigenaarschap en onderhoud als belangrijke aandachtspunten bij de overgang van POC naar productie.

#### NF-MA-05 - Codereviews en kwaliteitsborging

Requirements: Het ontwikkelproces ondersteunt codereviews en kwaliteitscontroles voordat de applicatie in productie gaat. Bij een SaaS-oplossing ligt de verantwoordelijkheid voor de kwaliteit bij de leverancier.  
Bron: BII: ~2-6 min, HI: ~3-5 min.  
Stakeholders: BS&IT, HIP, technisch manager.  
Uitleg: Codereviews en kwaliteitscontroles verkleinen de kans op fouten en ondersteunen kennisdeling, consistente code en onderhoudbaarheid.

#### NF-MA-06 - Technische keuzes documenteren

Requirements: Belangrijke technische keuzes moeten worden gedocumenteerd en onderbouwd.  
Bron: BII: ~6-8 min.  
Stakeholders: BS&IT, HIP, technisch manager.  
Uitleg: Bij maatwerk betreft dit onder andere architectuur- en technologiekeuzes. Bij SaaS gaat het om keuzes voor integratie, configuratie en implementatie.

#### NF-MA-07 - Interne ontwikkelbaarheid en doorontwikkeling

Requirements: De oplossing moet bij voorkeur door de Hanze zelfstandig kunnen worden aangepast en doorontwikkeld, zonder voor iedere functionele wijziging afhankelijk te zijn van de oorspronkelijke leverancier.  
Bron: BII: ~2 min, ~4 min, ~31-33 min, ~38-40 min.  
Stakeholders: BS&IT, technisch manager, functioneel manager.  
Uitleg: De Hanze onderzoekt de mogelijkheden om interne softwareontwikkelcapaciteit op te bouwen en centraal te organiseren. Zelfstandige doorontwikkeling biedt meer controle over de functionaliteit en vermindert leveranciersafhankelijkheid. Interne ontwikkeling is een voorkeur, geen verplichting. Bestaande oplossingen blijven een optie wanneer deze voldoende aansluiten op de behoeften van de Hanze.

### Integratie

#### NF-INT-01 - Sign-Up Tool toegankelijk vanuit Brightspace

Requirements: De Sign-Up Tool moet toegankelijk zijn vanuit de relevante Brightspace-content.  
Bron: VI: ~6-7 min, BI: ~10-14 min.  
Stakeholders: Regisseur, docenten, studenten, Brightspace-engineers.  
Uitleg: Brightspace is het LMS waarin studenten en docenten binnen de Hanze werken.

#### NF-INT-02 - Gebruik van het Brightspace-integratiemechanisme

Requirements: De oplossing ondersteunt een Brightspace-integratiemechanisme om de geauthenticeerde gebruiker en coursecontext veilig op te halen. Indien toepasbaar maakt de oplossing gebruik van Learning Tools Interoperability (LTI) 1.3/LTI Advantage.  
Bron: BI: ~10-14 min, ~19-20 min.  
Stakeholders: Regisseur, docenten, studenten, Brightspace-engineers, technisch manager.  
Uitleg: LTI is een standaard waarmee externe applicaties in een LMS zoals Brightspace kunnen worden geïntegreerd.

### Authenticatie en autorisatie

#### NF-AUT-01 - De Sign-Up Tool gebruikt SSO

Requirements: De tool maakt gebruik van de beschikbare single sign-on (SSO) binnen de Hanze. Wanneer gebruikers de tool vanuit een geauthenticeerde Hanzeomgeving openen, moet de oplossing deze context hergebruiken.  
Bron: PSI: ~15 min, BI: ~10-14 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, Brightspace-engineers.  
Uitleg: SSO maakt het mogelijk om gebruik te maken van de bestaande authenticatie binnen de Hanze.

#### NF-AUT-02 - Ondersteuning van RBAC

Requirements: De tool ondersteunt role-based access control (RBAC) voor gebruikers.  
Bron: VI: ~4-6 min, PSI: ~4 min, ~10 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: De rol van een gebruiker bepaalt mede tot welke functionaliteit en gegevens deze toegang heeft.

#### NF-AUT-03 - Multitenancy

Requirements: De Sign-Up Tool ondersteunt meerdere opleidingen binnen één applicatie, waarbij evenementen, registraties en het beheer daarvan logisch gescheiden zijn per organisatorische eenheid. Gebruikers krijgen uitsluitend toegang tot gegevens binnen hun geautoriseerde organisatorische context.  
Bron: VI: ~11-14 min, BII: ~17-19 min.  
Stakeholders: Regisseur, docenten, studenten, privacy & security, functioneel manager.  
Uitleg: Multitenancy maakt het mogelijk dat verschillende opleidingen dezelfde applicatie gebruiken, terwijl hun gegevens en beheermogelijkheden logisch gescheiden blijven. Hierdoor hoeft niet voor iedere opleiding een afzonderlijke applicatie te worden ontwikkeld.

### Betrouwbaarheid en data-integriteit

#### NF-BDI-01 - Ondersteuning van gelijktijdig gebruik

Requirements: Gelijktijdige acties mogen de capaciteit niet overschrijden. Een mislukte transactie mag geen gedeeltelijke of inconsistente toestand achterlaten.  
Bron: VI: ~0-3 min, ~10-11 min, ~15-16 min, HI: ~5-6 min.  
Stakeholders: Regisseur, docenten, studenten.  
Uitleg: De tool moet een betrouwbare bron zijn voor de registratiegegevens en de bezetting van tijdslots.

#### NF-BDI-02 - Technische monitoring en logging

Requirements: De oplossing ondersteunt technische monitoring en logging, zodat het technisch beheer de werking en beschikbaarheid van de applicatie kan bewaken en technische fouten kan onderzoeken.  
Bron: TKI: ~4-6 min.  
Stakeholders: Technisch manager.  
Uitleg: Monitoring en logging ondersteunen het detecteren en onderzoeken van operationele problemen. De oplossing moet aansluiten op de geldende beheer- en beveiligingsvereisten van de Hanze.

#### NF-BDI-03 - Audittrail van gebruikershandelingen

Requirements: De tool registreert aanmeldingen en administratieve wijzigingen in een audittrail. Hierbij legt de tool minimaal vast welke handeling is uitgevoerd, door wie, op welk onderdeel en op welk tijdstip.  
Bron: BII: ~4-5 min, PSI: ~10-11 min.  
Stakeholders: Privacy & security, technisch manager.  
Uitleg: Wijzigingen in registraties en evenementconfiguraties kunnen gevolgen hebben voor studenten en de planning. Een audittrail maakt het mogelijk te reconstrueren wat er is gebeurd.

## Maatwerkspecifieke requirements

Sommige requirements komen voort uit de architectuurkaders van de Hanze en interviews over softwareontwikkeling. Deze requirements zijn van toepassing op een maatwerkoplossing, maar niet op de interne architectuur van een SaaS-product.

### NF-MA-04 - Scheiding van presentatie, integratie en data

Requirements: De architectuur van een maatwerkoplossing scheidt de presentatie-, integratie- en datalaag.  
Bron: BII: ~11 min, architectuurkader §2.5 [@hanze2026applicatiekader, pp. 9-10].  
Stakeholders: BS&IT, HIP, technisch manager.  
Uitleg: De scheiding van lagen ondersteunt de onderhoudbaarheid van de applicatie en maakt verantwoordelijkheden voor de verwerking en opslag van gegevens inzichtelijk.

## Prioritering van requirements

De vastgestelde requirements verschillen in belang en noodzaak. Om onderscheid te maken tussen noodzakelijke en wenselijke requirements voor de beoogde oplossing, worden de requirements geprioriteerd.

### Productievoorwaarden

Naast de functionele en technische requirements stelt de Hanze voorwaarden aan de productie-inzet van een oplossing. Hieronder vallen:

- De privacyquickscan (NF-PS-05).
- De verwerkersovereenkomst, indien van toepassing (NF-PS-06).
- Eigenaarschap en onderhoud (NF-MA-02).
- Documentatie van technische keuzes (NF-MA-06).
- Goedkeuring van de Brightspace-integratie.

Deze voorwaarden worden afzonderlijk beoordeeld en maken geen onderdeel uit van de MoSCoW-prioritering. Voordat een oplossing in productie kan worden genomen, moet aan de toepasselijke voorwaarden worden voldaan.

### Methode

Voor het prioriteren van de requirements maken we gebruik van de MoSCoW-methode [@clegg1994]. Deze methode maakt onderscheid tussen vier categorieën:

- Must have: noodzakelijk voor een geschikte oplossing.
- Should have: belangrijk, maar niet noodzakelijk voor een werkbare oplossing.
- Could have: wenselijk, met een beperktere invloed op de bruikbaarheid.
- Won't have: valt buiten de huidige scope.

De MoSCoW-methode maakt onderscheid tussen hoofdcategorieën, maar biedt geen verdere prioritering binnen deze categorieën. Om dit mogelijk te maken, beoordelen we het belang en de noodzaak van requirements op een schaal van 1 tot 5 (zie @tbl:criteria).

| Score | Belang | Noodzaak |
|---|---|---|
| 1 | Weinig bijdrage aan het project | Niet noodzakelijk voor de beoogde oplossing |
| 2 | Beperkt voordeel | Gemakkelijk uitstelbaar of een eenvoudige workaround beschikbaar |
| 3 | Nuttige toevoeging aan de workflow | Uitstel veroorzaakt ongemak of extra handmatig werk |
| 4 | Grote bijdrage aan de workflow of een stakeholderbehoefte | Uitstel veroorzaakt veel extra werk; een workaround is nog mogelijk |
| 5 | Grote bijdrage aan het projectdoel | Bijna onmisbaar |

: Beoordelingscriteria voor belang en noodzaak {#tbl:criteria}

De prioriteitsscore is het product van het belang en de noodzaak van een requirement. @eq:req-prioriteit geeft de berekening weer.

$$
P(r)=
\begin{cases}
\infty, & \text{als } r \text{ een Must-requirement is}\\
B(r)\times N(r), & \text{anders}
\end{cases}
$$ {#eq:req-prioriteit}

Hierbij is $P(r)$ de prioriteit, $B(r)$ het belang en $N(r)$ de noodzaak van requirement $r$.

Must-requirements krijgen geen numerieke beoordeling van belang en noodzaak. Het oneindigheidssymbool geeft aan dat deze requirements harde voorwaarden vormen voor een geschikte oplossing.

### MoSCoW

Must-requirements worden onderling niet verder geprioriteerd. Aan alle Must-requirements moet worden voldaan.

Voor de overige requirements geeft de prioriteitsscore een verdere onderverdeling. De beoordeling van belang en noodzaak blijft een subjectieve inschatting. @tbl:moscowpriority geeft de relatie tussen de MoSCoW-categorieën en de prioriteitsscore weer.

| MoSCoW-categorie | Prioriteitsscore |
|---|---:|
| Must | ∞ |
| Should | 15-25 |
| Could | 8-12 |
| Won't | 1-6 |

: Relatie tussen MoSCoW en prioriteitsscore {#tbl:moscowpriority}

De classificatie richt zich eerst op het kernproces: het aanmaken van evenementen en het registreren daarvoor. Vervolgens zijn de requirements voor docenten en de niet-functionele requirements beoordeeld.

@tbl:requirement-priorities geeft de prioritering van de requirements weer.

| ID | Requirement | MoSCoW | Imp. (B) | Nec. (N) | Prio. (P) |
|---|---|---|---:|---:|---:|
| FN-ETM-01 | Sign-upevents creëren | Must | - | - | ∞ |
| FN-ETM-02 | Metadata vastleggen | Must | - | - | ∞ |
| FN-ETM-03 | Gereserveerde tijd opdelen in tijdslots | Must | - | - | ∞ |
| FN-ETM-04 | Capaciteit van tijdslots | Must | - | - | ∞ |
| FN-ETM-09 | Tijdslotstatus tonen | Must | - | - | ∞ |
| FN-ETM-06 | Pauzes markeren als niet registreerbaar | Should | 5 | 4 | 20 |
| FN-ETM-07 | Registratie heeft een openings- en sluitingstijd | Should | 5 | 4 | 20 |
| FN-ETM-08 | Registratie heeft een annuleringsdeadline | Should | 4 | 4 | 16 |
| FN-ETM-11 | Terugkerende of herbruikbare eventstructuren | Could | 4 | 3 | 12 |
| FN-ETM-12 | Rollende vrijgave van tijdslots | Could | 4 | 3 | 12 |
| FN-ETM-10 | Tijdslots genereren uit geïmporteerde planningsgegevens | Won't | 2 | 2 | 4 |
|  |  |  |  |  |  |
| FN-SR-01 | Registreren voor een tijdslot | Must | - | - | ∞ |
| FN-SR-05 | Eigen registratie bekijken | Must | - | - | ∞ |
| FN-SR-09 | Dubbele registraties voorkomen | Must | - | - | ∞ |
| FN-SR-07 | Sign-upevents alleen zichtbaar wanneer relevant | Should | 5 | 4 | 20 |
| FN-SR-02 | Annuleren binnen de annuleringsregels | Should | 4 | 4 | 16 |
| FN-SR-04 | Wijzigen van registratie | Should | 4 | 4 | 16 |
| FN-SR-08 | Notitie of opmerking van studenten | Won't | 2 | 1 | 2 |
|  |  |  |  |  |  |
| FN-DRO-02 | Groepsindelingsoverzicht per tijdslot | Must | - | - | ∞ |
| FN-DRO-04 | Een event instellen | Must | - | - | ∞ |
| FN-DRO-05 | Overzicht van alle deelnemers aan een event | Must | - | - | ∞ |
| FN-DRO-07 | Studenten handmatig registreren | Should | 4 | 4 | 16 |
| FN-DRO-09 | Events bewerken en verwijderen | Should | 4 | 4 | 16 |
| FN-DRO-10 | Eventstatus beheren | Could | 3 | 3 | 9 |
| FN-DRO-03 | Eventbeschrijving | Could | 4 | 2 | 8 |
| FN-DRO-08 | Studenten in bulk registreren | Won't | 3 | 2 | 6 |
|  |  |  |  |  |  |
| FN-EXP-01 | Deelnemerslijst genereren | Must | - | - | ∞ |
| FN-EXP-04 | Data-export beperken tot het minimum | Must | - | - | ∞ |
| FN-EXP-03 | Export of afdrukbare versie ondersteunen | Should | 4 | 4 | 16 |
|  |  |  |  |  |  |
| FN-CON-01 | Koppelen aan programma- en coursecontext | Must | - | - | ∞ |
| FN-CON-02 | Evenementen hebben standaardinstellingen | Could | 4 | 3 | 12 |
| FN-CON-04 | Generiek gebruik van de tool ondersteunen | Won't | 4 | 1 | 4 |
| FN-CON-05 | Evenementen beperken tot groepen of secties | Could | 4 | 3 | 12 |
|  |  |  |  |  |  |
| NF-PS-01 | Dataminimalisatie | Must | - | - | ∞ |
| NF-PS-02 | Alleen eigen registratie zichtbaar | Must | - | - | ∞ |
| NF-PS-03 | Registratie zonder beoordelingsgegevens | Must | - | - | ∞ |
| NF-PS-07 | Security-by-design | Must | - | - | ∞ |
| NF-PS-08 | Least privilege | Must | - | - | ∞ |
| NF-PS-09 | Bewaar- en verwijderingsregels voor gegevens | Should | 4 | 4 | 16 |
| NF-PS-04 | Gegevensstromen documenteren | Could | 4 | 3 | 12 |
| NF-PS-05 | Privacyquickscan | Productievoorwaarde | - | - | - |
| NF-PS-06 | Verwerkingsovereenkomst met externe partij | Productievoorwaarde | - | - | - |
|  |  |  |  |  |  |
| NF-MA-01 | Onderhoudbare en breed gedragen technologie | Must | - | - | ∞ |
| NF-MA-07 | Interne ontwikkelbaarheid en doorontwikkeling | Should | 5 | 4 | 20 |
| NF-MA-06 | Technische keuzes documenteren | Productievoorwaarde | - | - | - |
| NF-MA-05 | Codereviews en kwaliteitsborging | Should | 4 | 4 | 16 |
| NF-MA-02 | Eigenaarschap en onderhoud | Productievoorwaarde | - | - | - |
|  |  |  |  |  |  |
| NF-INT-01 | Sign-Up Tool toegankelijk vanuit Brightspace | Must | - | - | ∞ |
| NF-INT-02 | Brightspace-integratiemechanisme ondersteunen | Must | - | - | ∞ |
|  |  |  |  |  |  |
| NF-AUT-01 | De Sign-Up Tool gebruikt SSO | Must | - | - | ∞ |
| NF-AUT-02 | Ondersteuning van RBAC | Must | - | - | ∞ |
| NF-AUT-03 | Multitenancy | Won't | 5 | 1 | 5 |
|  |  |  |  |  |  |
| NF-BDI-01 | De tool moet overweg kunnen met gelijktijdig gebruik | Must | - | - | ∞ |
| NF-BDI-02 | Technische monitoring en logging | Should | 4 | 5 | 20 |
| NF-BDI-03 | Audittrail van gebruikershandelingen | Should | 4 | 4 | 16 |

: Prioritering requirements {#tbl:requirement-priorities column-widths="24,90,14,7,7,7"}

## Conclusie

De requirements laten zien dat de Sign-Up Tool verder gaat dan het vervangen van de registratie via Brightspace-groepen. De tool moet het volledige registratieproces ondersteunen, inclusief het voorbereiden en beheren van evenementen, studentenregistraties en deelnemersoverzichten.

De functionele requirements beschrijven de gewenste workflow. De niet-functionele requirements leggen vast binnen welke technische en organisatorische randvoorwaarden de oplossing moet werken. Privacy, security, toegangsbeheer, Brightspace-integratie, onderhoudbaarheid en data-integriteit vormen daarbij een integraal onderdeel van de oplossing.

De prioritering maakt onderscheid tussen noodzakelijke en wenselijke requirements voor de beoogde oplossing. De Must-requirements vormen de minimale eisen waaraan deze oplossing moet voldoen. De Should- en Could-requirements geven aanvullende behoeften weer. De Won't-requirements vallen buiten de huidige scope.

De prioritering betekent niet dat alle Must-requirements binnen de POC worden gerealiseerd of gevalideerd.

De algemene functionele en niet-functionele requirements vormen de criteria voor het vergelijken van de alternatieven. De maatwerkspecifieke requirements en productievoorwaarden blijven van toepassing waar relevant, maar worden afzonderlijk beoordeeld.