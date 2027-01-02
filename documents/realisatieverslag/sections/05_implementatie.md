# Implementatie {#sec:implementatie}

## Gerealiseerde architectuur {#sec:gerealiseerde-architectuur}

De implementatie volgt een drielaagsarchitectuur zoals beschreven in het ontwerpverslag [@vanderzande2026ontwerp]. De scheiding van verantwoordelijkheden is geïmplementeerd binnen één Django-applicatie, zoals te zien is in @fig:gerealiseerde-architectuur.

De presentatielaag gebruikt Django-templates, views en forms voor de verwerking van HTTP-requests, het valideren van invoer en het presenteren van informatie aan de gebruiker.

Binnen de applicatielaag halen selectors de gegevens op die nodig zijn voor de presentatielaag. De services implementeren de bedrijfsregels en verwerken wijzigingen aan evenementen, planningen en registraties. De LTI-adapter scheidt de platformintegratie van de overige applicatielogica. Hierdoor zijn de registratieservices niet rechtstreeks afhankelijk van Brightspace of het LTI-protocol.

De planningsgenerator is onafhankelijk van de presentatielaag en databaseopslag geïmplementeerd. Hierdoor kunnen planningen worden gegenereerd en geëvalueerd zonder ze op te slaan in de database.

De datalaag gebruikt Django-modellen en de ORM voor toegang tot PostgreSQL. Databaseconstraints bewaken de structurele integriteit, terwijl de services bedrijfsregels afdwingen die afhankelijk zijn van de actuele toestand of relaties tussen records.

![Gerealiseerde architectuur van de Sign-Up Tool](assets/generated/gerealiseerde_architectuur.png){#fig:gerealiseerde-architectuur width=95%}