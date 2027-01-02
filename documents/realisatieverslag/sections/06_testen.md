# Testen en validatie {#sec:testen-en-validatie}

## Testaanpak {#sec:testaanpak}

De tests zijn op verschillende niveaus geïmplementeerd. Unittests toetsen geïsoleerde functionaliteit, zoals de berekeningen van de planningsgenerator. Servicetests toetsen bedrijfsregels en de verwerking van wijzigingen in de database. Bij regeneratie wordt bijvoorbeeld bewust een databasefout veroorzaakt nadat gegevens zijn gewijzigd, om te controleren of de oorspronkelijke planning en registraties behouden blijven.

HTTP-tests controleren met behulp van de Django-testclient de verwerking van requests. Met negatieve tests wordt onder andere gecontroleerd of autorisatie en bedrijfsregels kunnen worden omzeild door rechtstreeks een request te versturen. Voorbeelden hiervan zijn ongeautoriseerde toegang en registraties voor niet-beschikbare tijdslots. De tests controleren daarbij niet alleen de HTTP-response, maar ook de toestand van de database. Zo wordt bij een mislukte wissel van tijdslot gecontroleerd of de oorspronkelijke registratie behouden blijft.

De concurrencytests gebruiken afzonderlijke databaseconnecties. Met de PostgreSQL-functie `pg_blocking_pids()` wordt gecontroleerd of transacties daadwerkelijk op elkaar wachten. Vervolgens controleren de tests of de gegevens na het afronden van de transacties consistent zijn.

De planningsgenerator wordt getoetst aan de gestelde planningsvoorwaarden. Voor een aantal algoritmen worden de resultaten vergeleken met uitkomsten die zijn verkregen door voor kleine configuraties alle mogelijke oplossingen te doorlopen.

Integratietests combineren de verschillende componenten, bijvoorbeeld bij het aanmaken en publiceren van een evenement en het registreren van een student. De geautomatiseerde testsuite wordt zowel lokaal als via Azure Pipelines uitgevoerd.
