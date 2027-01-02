# Requirementmatrix {#sec:requirementmatrix}

Deze bijlage geeft de beoordeling van de 56 requirements uit het analyseverslag [@vanderzande2026analyse] op basis van de gerealiseerde POC op 1 januari 2027. De ID's en MoSCoW-prioriteiten zijn ongewijzigd. De prioriteit blijkt uit de indeling van de tabellen; de oorspronkelijke scores staan in het analyseverslag. De aanvullende productievoorwaarde voor goedkeuring van de Brightspace-integratie heeft geen requirement-ID.

Realisatie geeft aan in hoeverre de vereiste functionaliteit of voorziening is gerealiseerd: volledig, deels, open of buiten scope. Validatie geeft aan in hoeverre het functioneren of de eigenschap is aangetoond: geslaagd, deels (gedeeltelijk), niet getest of niet van toepassing. Productievoorwaarden worden afzonderlijk beoordeeld; de aanduiding Open geeft aan dat de productievoorwaarde nog niet is afgerond.

De resultaten gelden voor de lokale POC met fictieve gebruikers. Een geslaagde technische validatie is geen formele acceptatie of bewijs van productiegeschiktheid. Bij gedeeltelijke validatie vermeldt de onderbouwing welk deel lokaal is aangetoond en welke verificatie nog ontbreekt. De acceptatiecriteria en testresultaten staan in @sec:testen-en-validatie; de gebruikersgerichte scenario's voor verdere validatie staan in @sec:acceptatie-en-demonstratiedraaiboek.

## Must-requirements

De beoordeling van de Must-requirements staat in @tbl:matrix-must.

| ID | Requirement | Realisatie | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| FN-ETM-01 | Sign-upevents creëren | Volledig | Geslaagd | AC-01; service- en HTTP-tests van geautoriseerde conceptcreatie binnen de course. |
| FN-ETM-02 | Metadata vastleggen | Volledig | Geslaagd | AC-01; metadata, dagen, perioden, docenten en veilige wijziging getest. Werkelijke modulecontext niet getest. |
| FN-ETM-03 | Gereserveerde tijd opdelen in tijdslots | Volledig | Geslaagd | AC-02; beide generatiemodi, uniforme duur, meerdere perioden, preview en bevestiging getest; referentie- en integratietests. |
| FN-ETM-04 | Capaciteit van tijdslots | Volledig | Geslaagd | AC-02/03/08; individuele en groepsslots, laatste plaats en expliciet bevestigde capaciteitsoverschrijding getest. |
| FN-ETM-09 | Tijdslotstatus tonen | Volledig | Geslaagd | Vier registratiestatussen op beide interfaces in HTTP-regressietests; afzonderlijke beheerblokkade (AC-13). |
| FN-SR-01 | Registreren voor een tijdslot | Volledig | Geslaagd | AC-03; lokale registratie via studentinterface en servicetests, inclusief volle en geblokkeerde slots en termijnen. |
| FN-SR-05 | Eigen registratie bekijken | Volledig | Geslaagd | AC-05; eigen datum, tijd, locatie en status zichtbaar; selector-, HTTP- en browsertests. |
| FN-SR-09 | Dubbele registraties voorkomen | Volledig | Geslaagd | AC-04; unieke registratie per student en evenement; model-, service- en concurrencytests. |
| FN-DRO-02 | Groepsindeling per tijdslot | Volledig | Geslaagd | AC-07; per tijdslot deelnemers, bezetting en capaciteit, ook bij lege slots; selector- en HTTP-tests. Leesrace bij dynamische instroom blijft mogelijk. |
| FN-DRO-04 | Een event instellen | Volledig | Deels | AC-01/02; evenementconfiguratie, planning en publicatie via de interface handmatig doorlopen. Zelfstandig gebruik door eindgebruikers niet geëvalueerd. |
| FN-DRO-05 | Overzicht van alle deelnemers aan een event | Volledig | Geslaagd | AC-07; alle actieve deelnemers per bevoegd evenement zichtbaar, ook bij andere docenten; course-isolatie getest. Leesrace en naamgeving docenten blijven aandachtspunten. |
| FN-EXP-01 | Deelnemerslijst genereren | Volledig | Geslaagd | AC-07; datum-, tijdslot- en docentfilters in deelnemersoverzicht en afdruk; selector-, HTTP- en browsertests. |
| FN-EXP-04 | Data-export beperken tot het minimum | Volledig | Geslaagd | Minimale afdrukvelden getest; geen technische gebruikers-ID’s, e-mail of beoordelingsgegevens. Browser kan eigen afdrukmetadata toevoegen. |
| FN-CON-01 | Koppelen aan programma- en coursecontext | Deels | Deels | AC-10; evenement gekoppeld aan lokaal gevalideerde coursecontext. Werkelijke programma-, course- en modulecontext en NRPS niet aangetoond. |
| NF-PS-01 | Data-minimalisatie | Deels | Deels | Minimale gegevens in views, afdruk, audit en launchopslag; lokale tests/review. Werkelijke claims, logs, retentie en gegevensketen nog beoordelen. |
| NF-PS-02 | Alleen eigen registratie zichtbaar | Volledig | Geslaagd | AC-05; student ziet alleen eigen registratie en bezetting; negatieve HTTP- en rol-/coursetests. |
| NF-PS-03 | Registratie zonder cijfers of resultaten | Volledig | Geslaagd | Datamodel, formulieren, registratieflows, afdruk en audit bevatten geen cijfers of resultaten; lokale tests/review. Werkelijke externe claims niet onderzocht. |
| NF-PS-07 | Security by design | Deels | Deels | Lokale autorisatie, veilige launchvalidatie, transacties en negatieve tests; technische reviews. Resterende autorisatie- en intentierisico’s en externe beveiligingsconfiguratie nog beoordelen. |
| NF-PS-08 | Least privilege | Deels | Deels | AC-10; lokale rol- en coursegrenzen, negatieve tests en hercontrole bij mutaties. Intrekking na laatste controle en externe rollevenscyclus blijven aandachtspunten. |
| NF-MA-01 | Onderhoudbare en breed gedragen technologie | Volledig | Geslaagd | Python, Django LTS en PostgreSQL toegepast; technologiekeuzes gedocumenteerd. Onafhankelijke schone installatie en overdracht staan nog open (NF-MA-07). |
| NF-INT-01 | Sign-Up Tool toegankelijk vanuit Brightspace | Deels | Deels | Ondertekende lokale LTI-launch in iframe en apart venster; daadwerkelijke toegang vanuit Brightspace-content en cross-site browsergedrag niet getest. |
| NF-INT-02 | Brightspace-integratie ondersteunen | Volledig | Deels | LTI 1.3-mechanisme geïmplementeerd; geldige en ongeldige lokale launches, claims en replay getest. Werkelijke interoperabiliteit met Brightspace niet gevalideerd. |
| NF-AUT-01 | De Sign-Up Tool gebruikt SSO | Deels | Deels | Lokale ondertekende LTI-launch zonder afzonderlijk toolwachtwoord; Hanze-SSO, afmelding en externe browserintegratie niet getest. |
| NF-AUT-02 | Ondersteuning van RBAC | Volledig | Deels | AC-10; rol-per-course en lokale mapping Learner/Instructor, inclusief negatieve tests en browserisolatie. Werkelijke roltoewijzing en intrekking vanuit Brightspace niet gevalideerd. |
| NF-BDI-01 | De tool moet overweg kunnen met gelijktijdig gebruik | Volledig | Geslaagd | AC-09; PostgreSQL-concurrencytests voor registratie en gegevensintegriteit, inclusief rollback; afzonderlijke eindrun 46/46. Geen loadtest. |

: Must-requirements {#tbl:matrix-must column-widths="17,22,13,13,35"}

## Should-requirements

De beoordeling van de Should-requirements staat in @tbl:matrix-should.

| ID | Requirement | Realisatie | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| FN-ETM-06 | Pauzes markeren als niet registreerbaar | Volledig | Geslaagd | AC-02; generator en servicetests: pauzes, lunch en buffers zijn niet registreerbaar. |
| FN-ETM-07 | Registratie heeft een openings- en sluitingstijd | Volledig | Geslaagd | Service- en HTTP-tests van openings- en sluitingsgrenzen; termijnen configureerbaar via medewerkerinterface. |
| FN-ETM-08 | Deadline voor annuleren | Volledig | Geslaagd | AC-11; afzonderlijke annuleringsgrens, service- en HTTP-tests; wijzigen blijft mogelijk tot sluiting. |
| FN-SR-07 | Sign-upevents alleen zichtbaar wanneer relevant | Deels | Deels | Student ziet gepubliceerde evenementen in de actieve lokale course; negatieve directe URL-tests. Werkelijke Brightspace-inschrijvingen en modulecontext niet getoetst. |
| FN-SR-02 | Annuleren binnen de annuleringsregels | Volledig | Geslaagd | AC-11; annuleren van eigen registratie binnen termijn, status en bezetting bijgewerkt; service- en HTTP-tests. |
| FN-SR-04 | Wijzigen van registratie | Volledig | Geslaagd | AC-06; atomaire wissel en behoud oude registratie bij mislukking getest. Verouderd formulier kan recentere eigen keuze overschrijven. |
| FN-DRO-07 | Studenten handmatig registreren | Volledig | Geslaagd | Handmatig toevoegen, wijzigen en annuleren voor bekende courseleden getest; selectie en capaciteitscontrole. NRPS ontbreekt; onbekende courseleden niet beschikbaar. |
| FN-DRO-09 | Events bewerken en verwijderen | Volledig | Geslaagd | Metadata wijzigen, veilige verwijdering zonder registratierecords en bevestigde regeneratie (AC-12) getest; kandidaatannulering kan recentere kandidaatwijzigingen verwijderen. |
| FN-EXP-03 | Export of afdrukbare versie ondersteunen | Volledig | Geslaagd | AC-07; afdrukbare deelnemerslijst met dezelfde filters, getest in browser; geen bredere exportformaten of fysieke afdrukvalidatie. |
| NF-PS-09 | Bewaren en verwijderen van gegevens | Deels | Deels | Verwijdering bij regeneratie en veilige eventverwijdering getest; auditcontext behouden. Bewaar- en archiveringsbeleid niet vastgesteld. |
| NF-MA-07 | Interne aanpassing en verdere ontwikkeling | Deels | Deels | Modulaire broncode, tests, lockfile, README en CI aanwezig. Schone installatie en zelfstandige overdracht aan Hanze nog niet geverifieerd. |
| NF-MA-05 | Codereviews en kwaliteitsborging | Volledig | Geslaagd | Vijf afzonderlijke AI-gestuurde technische reviews, regressietests en groene CI op eindcommit. Geen menselijke onafhankelijke review of productie-vrijgaveprocedure. |
| NF-BDI-02 | Technische monitoring en logging | Deels | Deels | Django-/containerlogs en LTI-foutlogging aanwezig. Geen operationele monitoring, alarmering of beschikbaarheidsbewaking. |
| NF-BDI-03 | Audittrail van gebruikersacties | Deels | Deels | Transactieve audit van registratie- en beheerwijzigingen, inclusief actor, handeling, object en tijd. Aanmeld-audit en retentie ontbreken. |

: Should-requirements {#tbl:matrix-should column-widths="17,22,13,13,35"}

## Could-requirements

De beoordeling van de Could-requirements staat in @tbl:matrix-could.

| ID | Requirement | Realisatie | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| FN-ETM-11 | Terugkerende of herbruikbare eventstructuren | Open | Niet getest | Niet geïmplementeerd; geen herbruikbare of terugkerende evenementstructuren. |
| FN-ETM-12 | Rollende vrijgave van tijdslots | Open | Niet getest | Niet geïmplementeerd; geen gefaseerde vrijgave van tijdslots. |
| FN-DRO-10 | Eventstatus beheren | Deels | Deels | Concept/publicatie en termijngebonden status werken; blokkering en regeneratieschorsing getest. Geen afzonderlijke sluitings- of archiveringsactie. |
| FN-DRO-03 | Beschrijving van evenement | Volledig | Geslaagd | Beschrijving invoeren, opslaan en tonen bij medewerkers en studenten; service- en HTTP-tests. |
| FN-CON-02 | Standaard-instellingen per evenement | Deels | Deels | Vaste standaardwaarden in formulieren; instellingen per evenement aanpasbaar. Geen herbruikbaar configureerbaar profiel. |
| FN-CON-05 | Evenementen beperken tot groepen of secties | Open | Niet getest | Niet geïmplementeerd; toegang beperkt op course, niet op groepen of secties. |
| NF-PS-04 | Datastromen documenteren | Deels | Deels | Ontwerp- en technische documentatie beschrijven lokale gegevensstromen. Werkelijke claims, externe partijen, logs, NRPS en retentie nog inventariseren. |

: Could-requirements {#tbl:matrix-could column-widths="17,22,13,13,35"}

## Won’t-requirements

De bewust buiten scope gelaten requirements staan in @tbl:matrix-wont.

| ID | Requirement | Realisatie | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| FN-ETM-10 | Tijdslots uit geïmporteerde planningsdata | Buiten scope | N.v.t. | Uitwisseling van externe planningsbestanden valt buiten de POC-scope. |
| FN-SR-08 | Notitie of opmerking van studenten | Buiten scope | N.v.t. | Studentnotities vallen buiten de POC-scope. |
| FN-DRO-08 | Studenten in bulk registreren | Buiten scope | N.v.t. | Bulkregistratie valt buiten de POC-scope. |
| FN-CON-04 | Generiek gebruik van de tool ondersteunen | Buiten scope | N.v.t. | Breder generiek gebruik binnen andere opleidingen is buiten scope en niet getoetst. |
| NF-AUT-03 | Multitenancy | Buiten scope | N.v.t. | Organisatorische multitenancy valt buiten scope; lokale logische course-scheiding is wel getest. |

: Won’t-requirements {#tbl:matrix-wont column-widths="17,22,13,13,35"}

## Productievoorwaarden

De afzonderlijke productievoorwaarden staan in @tbl:matrix-productie.

| ID | Voorwaarde | Status | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| NF-PS-05 | Privacyquickscan | Open | Niet getest | Nog uit te voeren vóór productie-inzet met daadwerkelijke persoonsgegevens; POC gebruikt fictieve gegevens. |
| NF-PS-06 | Overeenkomst met externe verwerker | Open | Niet getest | Toepasselijkheid en eventuele overeenkomst nog bepalen bij keuzes over hosting, beheer en externe verwerking. |
| NF-MA-06 | Technische keuzes documenteren | Open | Deels | Ontwerp, realisatieverslag en technische documentatie beschrijven belangrijke keuzes. Productie- en overdrachtsdocumentatie nog niet afgerond. |
| NF-MA-02 | Eigenaarschap en onderhoud | Open | Niet getest | Toekomstig eigenaarschap en verantwoordelijkheid voor het onderhoud zijn nog niet vastgesteld. |
| — | Goedkeuring Brightspace-integratie | Open | Niet getest | Hanze-testomgeving niet beschikbaar; daadwerkelijke deployment en goedkeuring staan open. |

: Productievoorwaarden {#tbl:matrix-productie column-widths="17,24,10,13,36"}

## Maatwerkspecifieke requirement

De beoordeling van de aanvullende maatwerkspecifieke requirement staat in @tbl:matrix-maatwerk.

| ID | Requirement | Realisatie | Validatie | Onderbouwing / beperking |
| --- | --- | --- | --- | --- |
| NF-MA-04 | Scheiding van presentatie, integratie en data | Volledig | Geslaagd | Modulaire Django-architectuur met afzonderlijke presentatie, LTI-integratie en domein-/datalagen; lokale code- en architectuurbeoordeling. |

: Maatwerkspecifieke requirement {#tbl:matrix-maatwerk column-widths="17,22,13,13,35"}
