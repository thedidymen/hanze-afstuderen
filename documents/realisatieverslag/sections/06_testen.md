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