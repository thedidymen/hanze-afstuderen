# Testen en validatie {#sec:testen-en-validatie}

## Testaanpak {#sec:testaanpak}

De tests zijn op verschillende niveaus geïmplementeerd. Unittests toetsen geïsoleerde functionaliteit, zoals de berekeningen van de planningsgenerator. Servicetests toetsen bedrijfsregels en de verwerking van wijzigingen in de database. Bij regeneratie wordt bijvoorbeeld bewust een databasefout veroorzaakt nadat gegevens zijn gewijzigd, om te controleren of de oorspronkelijke planning en registraties behouden blijven.

HTTP-tests controleren met behulp van de Django-testclient de verwerking van requests. Met negatieve tests wordt onder andere gecontroleerd of autorisatie en bedrijfsregels kunnen worden omzeild door rechtstreeks een request te versturen. Voorbeelden hiervan zijn ongeautoriseerde toegang en registraties voor niet-beschikbare tijdslots. De tests controleren daarbij niet alleen de HTTP-response, maar ook de toestand van de database. Zo wordt bij een mislukte wissel van tijdslot gecontroleerd of de oorspronkelijke registratie behouden blijft.

De concurrencytests gebruiken afzonderlijke databaseconnecties. Met de PostgreSQL-functie `pg_blocking_pids()` wordt gecontroleerd of transacties daadwerkelijk op elkaar wachten. Vervolgens controleren de tests of de gegevens na het afronden van de transacties consistent zijn.

De planningsgenerator wordt getoetst aan de gestelde planningsvoorwaarden. Voor een aantal algoritmen worden de resultaten vergeleken met uitkomsten die zijn verkregen door voor kleine configuraties alle mogelijke oplossingen te doorlopen.

Integratietests combineren de verschillende componenten, bijvoorbeeld bij het aanmaken en publiceren van een evenement en het registreren van een student. De geautomatiseerde testsuite wordt zowel lokaal als via Azure Pipelines uitgevoerd.

## Testresultaten {#sec:testresultaten}

Aan het einde van het ontwikkeltraject bevat de testsuite 776 geautomatiseerde tests. @tbl:testverdeling laat de verdeling over de verschillende testmodules zien.

| Testgroep | Aantal tests |
|---|---:|
| Services | 260 |
| Events HTTP-views | 155 |
| Planningsgenerator | 111 |
| Accounts en courses | 59 |
| Events concurrency | 45 |
| Datamodellen | 40 |
| Selectors | 35 |
| LTI-integratie | 35 |
| Core en demo | 20 |
| Events integratie | 16 |
| Totaal | 776 |

: Verdeling van de geautomatiseerde tests {#tbl:testverdeling}

De complete testsuite is lokaal geslaagd, net als de afzonderlijke uitvoering van de 46 concurrencytests. Ook de laatste Azure Pipeline-run is geslaagd.

Op 2 januari 2027 zijn aanvullende kwaliteitsmetingen uitgevoerd. De resultaten hiervan staan in @tbl:kwaliteitsmetingen.

| Indicator | Meetinstrument | Resultaat |
|---|---|---|
| Statementdekking | Coverage.py 7.18.1 | 96,36% |
| Branchdekking | Coverage.py 7.18.1 | 89,87% |
| Cyclomatische complexiteit | Radon 6.0.1 | Gemiddeld 3,36 (A) |
| Applicatiecode | cloc 2.12 | 12.423 regels |
| Testcode | cloc 2.12 | 18.958 regels |
| Dependency-audit | uv 0.14.0 | Geen bekende kwetsbaarheden in 18 packages |

: Aanvullende kwaliteitsmetingen {#tbl:kwaliteitsmetingen}

De coverage- en complexiteitsmetingen sluiten testcode en databasemigraties uit.

Met coverage wordt inzicht verkregen in welke delen van de applicatie door de tests worden uitgevoerd. Statementdekking geeft aan welk percentage van de uitvoerbare statements is bereikt. Branchdekking kijkt daarnaast naar de verschillende vertakkingen in de code, bijvoorbeeld beide uitkomsten van een conditionele controle [@coverageBranchMeasurement].

Het verschil tussen beide percentages geeft aan dat niet alle vertakkingen in de uitgevoerde code zijn getest. Een hoge coverage betekent overigens niet dat de uitgevoerde code ook correct functioneert. Dit hangt mede af van wat de tests daadwerkelijk controleren [@bender2020testing].

Cyclomatische complexiteit geeft inzicht in het aantal onafhankelijke uitvoeringspaden binnen een functie. Naarmate een functie meer beslispunten bevat, neemt ook het aantal te begrijpen en te testen scenario's toe. De meting helpt daarmee functies te identificeren die extra aandacht verdienen bij het testen en onderhouden van de applicatie [@radonCodeMetrics].

Radon gebruikt een classificatie van A tot en met F, waarbij A de laagste complexiteit vertegenwoordigt [@radonClassification]. Van de 396 geanalyseerde functies, methoden en klassen hebben er 14 een C-classificatie gekregen. Er zijn geen D-, E- of F-classificaties gevonden.

De hoogste complexiteit komt voornamelijk voor bij autorisatie- en validatiefuncties, waarin meerdere voorwaarden worden gecontroleerd. Een hogere complexiteit is daarmee niet automatisch een indicatie van een slechte implementatie.

De meting van de codeomvang omvat ook HTML en CSS. De testcode is ongeveer anderhalf keer zo omvangrijk als de applicatiecode.

De metingen geven aanvullend inzicht in de implementatie, maar bewijzen op zichzelf niet dat de code correct of veilig is.

## Technische reviews {#sec:technische-reviews}

Vijf technische reviews zijn uitgevoerd met behulp van Codex in afzonderlijke sessies. Naast het toetsen van de implementatie aan het technisch ontwerp zijn de bestaande testsuite en aanvullende tests uitgevoerd.

De review van het evenementbeheer bracht een defect in de detailpagina van een evenement aan het licht. Eerder opgeslagen beschikbaarheidsperioden werden niet getoond, waardoor de bijbehorende beheeracties niet toegankelijk waren. De bestaande HTTP-tests hadden dit niet gedetecteerd omdat deze rechtstreeks gebruikmaakten van de URL's van de beheeracties. Er zijn regressietests toegevoegd om te controleren of de opgeslagen perioden en bijbehorende beheeracties zichtbaar zijn.

Een andere bevinding betrof de bevestiging van destructieve handelingen. Ongeldige bevestigingswaarden, zoals `0` en `no`, werden geaccepteerd bij het verwijderen van een evenement en het regenereren van een planning. Hierdoor konden gegevens onbedoeld worden verwijderd. De bevestigingsvalidatie is aangescherpt en met regressietests voor ontbrekende, ongeldige en dubbele bevestigingswaarden gecontroleerd.

Ook bij de LTI-integratie zijn tekortkomingen vastgesteld, waaronder het hergebruik van een eerder gevalideerde launch en het accepteren van tokens die naast de geregistreerde ontvanger ook een onbekende ontvanger bevatten. Beide bevindingen zijn opgelost. De aangescherpte tokenvalidatie is na de laatste review met aanvullende regressietests gecontroleerd, maar niet opnieuw afzonderlijk gereviewd.

Niet alle bevindingen zijn opgelost. @tbl:open-reviewbevindingen geeft een overzicht van de belangrijkste resterende bevindingen en mogelijke vervolgmaatregelen.

| Bevinding | Gevolg | Vervolgmaatregel |
|---|---|---|
| Verouderd registratieformulier | Een student kan een recentere eigen registratie overschrijven. | Aanvullende versiecontrole. |
| Verouderd annuleringsformulier bij regeneratie | Recentere kandidaatwijzigingen kunnen verloren gaan. De oorspronkelijke planning blijft intact. | Controle van de kandidaatrevisie. |
| Gelijktijdige intrekking van autorisatie | Een reeds toegelaten reguliere transactie kan nog worden afgerond. | Heroverwegen van de autorisatiegrens. |
| Externe browserintegratie | Een LTI-launch vanuit een externe site kan mislukken door browserbeveiliging. | Configuratie en validatie binnen Brightspace. |
| Gelijktijdige instroom van studenten | De deelnemersselectie kan tijdelijk een fout geven. | Consistent ophalen van gegevens. |
| Gelijke of ontbrekende docentnamen | Medewerkers kunnen docenten niet altijd onderscheiden. | Onderscheidende labels in de gebruikersinterface. |
| Vooraf inconsistente registratiegegevens | Het verwijderen van een evenement kan een serverfout veroorzaken. De transactie wordt teruggedraaid. | Aanvullende validatie en foutafhandeling. |
| Toegankelijkheid van beheeracties | Herhaalde actieknoppen zijn zonder tabelcontext niet altijd onderscheidbaar. | Beschrijvende toegankelijke namen toevoegen. |

: Resterende bevindingen uit de technische reviews {#tbl:open-reviewbevindingen}

De gevolgen van de verouderde formulieren zijn begrensd. De autorisatie- en capaciteitscontroles blijven van toepassing en de oorspronkelijke planning blijft bij annulering van regeneratie behouden. Er is daarom voor gekozen om tijdens de afronding van de POC geen verdere wijzigingen aan de kernservices door te voeren. Voor de demonstratie wordt per gebruiker met één actuele bewerkingspagina gewerkt.

Andere bevindingen hebben voornamelijk betrekking op omstandigheden die binnen de lokale POC met fictieve gebruikers niet of beperkt voorkomen. Deze vormen aandachtspunten bij verdere ontwikkeling en integratie binnen de Hanze.

## Functionele validatie {#sec:functionele-validatie}

De dertien acceptatiecriteria zijn gebruikt om de voortgang van de functionele validatie tijdens de ontwikkeling te volgen. @tbl:voortgang-validatie laat de voortgang aan het einde van elk realisatieblok zien.

| Realisatieblok | Geslaagd | Gedeeltelijk | Niet volledig getest |
|---|---:|---:|---:|
| 3 | 6 | 1 | 6 |
| 4 | 9 | 1 | 3 |
| 5 | 12 | 1 | 0 |
| 6 | 12 | 1 | 0 |

: Voortgang van de lokale technische validatie {#tbl:voortgang-validatie}

Naast de geautomatiseerde tests is de applicatie handmatig getest in de browser. Een evenement met meerdere beschikbaarheidsperioden is aangemaakt en gepubliceerd. Hierna konden studenten zich registreren voor verschillende tijdslots. Ook deelnemersbeheer, afdrukken, regeneratie en toegangsbeperkingen zijn in de browser getest.

De uiteindelijke validatieresultaten staan in @tbl:acceptatiecriteria-resultaten.

| ID | Acceptatiecriterium (verkort) | Validatiemethode | Resultaat |
|---|---|---|---|
| AC-01 | Evenement en beschikbaarheidsperioden aanmaken | Service-, HTTP- en browsertests | Geslaagd |
| AC-02 | Tijdslots genereren | Generator- en integratietests | Geslaagd |
| AC-03 | Registreren binnen capaciteit | Service-, HTTP- en browsertests | Geslaagd |
| AC-04 | Eén actieve registratie per evenement | Model- en servicetests | Geslaagd |
| AC-05 | Privacy van studenten | Selector- en HTTP-tests | Geslaagd |
| AC-06 | Registratie wijzigen | Service- en HTTP-tests | Geslaagd |
| AC-07 | Deelnemerslijsten bekijken | Selector-, HTTP- en browsertests | Geslaagd |
| AC-08 | Expliciete capaciteitsoverschrijding | Service-, HTTP- en concurrencytests | Geslaagd |
| AC-09 | Gegevensintegriteit bij gelijktijdige registraties | PostgreSQL-concurrencytests | Geslaagd |
| AC-10 | Course- en rolgebonden toegang | Autorisatie-, LTI- en browsertests | Gedeeltelijk |
| AC-11 | Annuleringsdeadline | Service- en HTTP-tests | Geslaagd |
| AC-12 | Veilige regeneratie | Service-, HTTP-, concurrency- en browsertests | Geslaagd |
| AC-13 | Tijdslots blokkeren en vrijgeven | Service-, HTTP- en concurrencytests | Geslaagd |

: Resultaten van de lokale technische validatie {#tbl:acceptatiecriteria-resultaten}

AC-10 blijft gedeeltelijk gevalideerd omdat de daadwerkelijke coursecontext en rollen binnen de Brightspace-omgeving van de Hanze nog niet konden worden geverifieerd. Een reguliere transactie kan nog worden afgerond wanneer de toegangsrechten na de laatste autorisatiecontrole worden ingetrokken.

De acceptatieresultaten hebben betrekking op de technische validatie van de lokale POC. Eindgebruikers hebben de applicatie nog niet geëvalueerd en er heeft nog geen formele acceptatie plaatsgevonden. Het acceptatie- en demonstratiedraaiboek in @sec:acceptatie-en-demonstratiedraaiboek beschrijft de testscenario's en vormt de basis voor verdere validatie.
