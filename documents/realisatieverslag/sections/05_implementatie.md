# Implementatie {#sec:implementatie}

## Gerealiseerde architectuur {#sec:gerealiseerde-architectuur}

De implementatie volgt een drielaagsarchitectuur zoals beschreven in het ontwerpverslag [@vanderzande2026ontwerp]. De scheiding van verantwoordelijkheden is geïmplementeerd binnen één Django-applicatie, zoals te zien is in @fig:gerealiseerde-architectuur.

![Gerealiseerde architectuur van de Sign-Up Tool](assets/generated/gerealiseerde_architectuur.png){#fig:gerealiseerde-architectuur width=95%}

De presentatielaag gebruikt Django-templates, views en forms voor de verwerking van HTTP-requests, het valideren van invoer en het presenteren van informatie aan de gebruiker.

Binnen de applicatielaag halen selectors de gegevens op die nodig zijn voor de presentatielaag. De services implementeren de bedrijfsregels en verwerken wijzigingen aan evenementen, planningen en registraties. De LTI-adapter scheidt de platformintegratie van de overige applicatielogica. Hierdoor zijn de registratieservices niet rechtstreeks afhankelijk van Brightspace of het LTI-protocol.

De planningsgenerator is onafhankelijk van de presentatielaag en databaseopslag geïmplementeerd. Hierdoor kunnen planningen worden gegenereerd en geëvalueerd zonder ze op te slaan in de database.

De datalaag gebruikt Django-modellen en de ORM voor toegang tot PostgreSQL. Databaseconstraints bewaken de structurele integriteit, terwijl de services bedrijfsregels afdwingen die afhankelijk zijn van de actuele toestand of relaties tussen records.

## Identiteit, integratie en autorisatie {#sec:identiteit-integratie-autorisatie}

Voor de LTI 1.3-integratie zijn drie bibliotheken overwogen: PyLTI1p3 (2.0.0), django-lti (0.11.0) en pylti1p3next (2.0.2). De laatste is gekozen vanwege de compatibiliteit met Python 3.14, de recentere onderhoudsactiviteiten ten opzichte van PyLTI1p3 en de mogelijkheid om het eigen datamodel van de applicatie te behouden zonder aanvullende bibliotheekspecifieke Django-modellen te introduceren [@pyLti1p3Package; @djangoLtiPackage; @pyLti1p3NextPackage]. De compatibiliteit met de bestaande technologiestack is onderzocht voorafgaand aan de implementatie van de integratie. 

De applicatie identificeert gebruikers aan de hand van de combinatie van de LTI-issuer en subject, in plaats van een naam of e-mailadres. Een UUIDv7 dient als interne Django-gebruikersnaam. De applicatie legt rollen per course vast. Hierdoor kan een gebruiker student zijn in de ene course en medewerker in een andere.

Bij het starten van een LTI-login legt de applicatie een loginpoging vast in PostgreSQL. Deze bevat gegevens waarmee de applicatie de ontvangen launch kan koppelen aan de oorspronkelijke loginpoging en browsersessie. De loginpoging is vijf minuten geldig.

Bij ontvangst van de LTI-launch valideert de LTI-adapter het ondertekende identiteitstoken [@1edtechLtiImplementation]. De applicatie controleert vervolgens of de bijbehorende loginpoging geldig en nog niet gebruikt is. Een atomaire transactie met een rijvergrendeling voorkomt dat dezelfde loginpoging meerdere keren wordt gebruikt [@djangoTransactions; @postgresqlLocking]. Pas na succesvolle validatie en verwerking van de gebruikers- en coursegegevens start de applicatie een geauthenticeerde sessie. @fig:gerealiseerde-lti-launch illustreert dit proces.

![Gerealiseerde LTI 1.3-launch](assets/generated/gerealiseerde_lti_launch.png){#fig:gerealiseerde-lti-launch width=95%}

Bij elk beschermd request controleert de applicatie het actuele account, de toegang tot de course, de rol en het verificatietijdstip. De geverifieerde coursecontext is maximaal één uur geldig.

Omdat er geen Brightspace-testomgeving van de Hanze beschikbaar was, is een lokale platformsimulator geïmplementeerd. Deze voert een OIDC-login uit en genereert een ondertekend LTI-token. De simulator en de applicatie zijn toegankelijk via verschillende poorten op localhost. Dit creëert verschillende origins, terwijl de browser beide als dezelfde site beschouwt. De lokale omgeving reproduceert daardoor niet alle browserbeperkingen, in het bijzonder de beperkingen voor cross-site cookies bij het integreren van de applicatie in Brightspace.

Een aparte demonstratielogin maakt het mogelijk de applicatie onafhankelijk van de LTI-integratie te testen. Deze login creëert een fictieve gebruikers- en coursecontext zonder gebruik te maken van het LTI-protocol.

De integratie binnen de Brightspace-omgeving van de Hanze en de bijbehorende browserbeperkingen zijn nog niet gevalideerd. NRPS-synchronisatie is niet geïmplementeerd.

## Registratie en gegevensintegriteit {#sec:registratie-en-gegevensintegriteit}

Een belangrijke voorwaarde voor het registratieproces is dat een student maximaal één actieve registratie per evenement kan hebben. Om dit te waarborgen, dwingt een databaseconstraint een unieke combinatie van gebruiker en evenement af [@postgresqlConstraints]. Geannuleerde registraties blijven in de database en worden opnieuw geactiveerd wanneer een student zich opnieuw registreert.

Het evenement is via de relaties tussen het tijdslot, de beschikbaarheidsperiode en de evenementdag te achterhalen. Door het evenement ook rechtstreeks in de registratie vast te leggen, kan de database de unieke combinatie van gebruiker en evenement afdwingen. Deze redundantie vereist wel een aanvullende controle in de registratieservice om vast te stellen dat het geselecteerde tijdslot daadwerkelijk bij hetzelfde evenement hoort.

Databaseconstraints alleen voorkomen niet dat twee studenten zich gelijktijdig registreren voor de laatste beschikbare plaats. De applicatie combineert hiervoor atomaire transacties met rijvergrendeling in PostgreSQL [@djangoTransactions; @postgresqlLocking]. Elke registratietransactie vergrendelt het bijbehorende evenement voordat de applicatie de actuele autorisatie, deadlines, beschikbaarheid en capaciteit controleert.

@fig:gelijktijdige-registratie illustreert hoe een tweede transactie wacht totdat de eerste is afgerond, voordat deze de actuele capaciteit controleert.

![Gelijktijdige registratie voor de laatste beschikbare plaats](assets/generated/gelijktijdige_registratie.png){#fig:gelijktijdige-registratie width=95%}

Het vergrendelen van het evenement in plaats van individuele tijdslots vermindert de complexiteit van handelingen die meerdere tijdslots beïnvloeden, zoals het wijzigen van een registratie of het regenereren van een planning. Een nadeel is dat wijzigingen binnen hetzelfde evenement sequentieel worden verwerkt.

Wanneer een student van tijdslot verandert, wijzigt de applicatie de bestaande registratie in plaats van deze te annuleren en een nieuwe aan te maken. Als de handeling mislukt, blijft de oorspronkelijke registratie intact. De applicatie legt relevante auditr egels binnen dezelfde transactie vast.

De applicatie controleert de actuele autorisatie opnieuw nadat de evenementvergrendeling is verkregen. Een lopende transactie kan echter nog afronden wanneer de autorisatie na deze laatste controle wordt ingetrokken. Bij het annuleren van een registratie controleert de applicatie bovendien of het ingediende formulier nog overeenkomt met de actuele registratie. Niet alle handelingen beschikken over deze aanvullende controle.

De studentselectors retourneren data transfer objects (DTO's) met uitsluitend de gegevens die nodig zijn voor de studenteninterface, waaronder de geaggregeerde bezetting van tijdslots en de eigen registratie. Individuele registratierecords van andere studenten worden niet aan de presentatie doorgegeven.

