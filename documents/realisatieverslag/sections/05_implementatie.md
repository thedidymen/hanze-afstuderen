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

## Evenementbeheer en planningsgeneratie {#sec:evenementbeheer-en-planningsgeneratie}

Medewerkers configureren een evenement door de datums, beschikbaarheidsperioden, capaciteit en planningsregels vast te stellen. Elke dag kan bestaan uit meerdere beschikbaarheidsperioden met toegewezen docenten en een optionele lunchpauze.

De generator ondersteunt twee modi:

- Vaste tijdslotduur: maximaliseert het aantal tijdslots.
- Vast aantal tijdslots: bepaalt de langst mogelijke uniforme tijdslotduur in stappen van vijf minuten.

De generator maakt onderscheid tussen harde voorwaarden en planningsvoorkeuren. Beschikbaarheid, lunchduur, de minimale en maximale pauzeduur en het maximale aantal opeenvolgende tijdslots zijn harde voorwaarden. De gewenste pauzeduur, de gewenste begintijd van de lunch en een evenwichtige verdeling zijn secundaire doelen. Overgebleven tijd wordt toegekend aan buffers. Grote buffers en ongebruikte beschikbaarheidsperioden leiden tot waarschuwingen.

Bijvoorbeeld: binnen een beschikbaarheidsperiode van 120 minuten passen drie tijdslots van 25 minuten wanneer een gewenste pauzeduur van 25 minuten wordt aangehouden en maximaal twee tijdslots elkaar mogen opvolgen. Door de pauzeduur binnen de ingestelde grenzen te verkorten naar 20 minuten, passen er vier tijdslots.

Bij het genereren van een vast aantal tijdslots verdeelt de generator de tijdslots naar verhouding van de beschikbare tijd, rekening houdend met de maximale capaciteit van de verschillende perioden. Het allocatiealgoritme minimaliseert hierbij de totale absolute afwijking van de ideale proportionele verdeling.

De initiële implementatie gebruikte dynamic programming (DP). Dit algoritme verwerkt de perioden achtereenvolgens en bewaart voor ieder haalbaar tussentotaal de beste deeloplossing. Hoewel deze aanpak een optimale verdeling oplevert voor de gekozen scoringsfunctie, moeten hiervoor meerdere deeloplossingen worden bijgehouden en vergeleken.

Tijdens de technische review bleek dat een eenvoudiger greedy algoritme voor deze scoringsfunctie volstaat. Dit algoritme wijst steeds één tijdslot toe aan de periode waar deze toewijzing de kleinste verandering in de afwijkingsscore veroorzaakt.

De marginale kosten van ieder volgend tijdslot binnen een periode nemen niet af. Daarnaast kan de afwijking per periode onafhankelijk worden berekend. Hierdoor kan het greedy algoritme dezelfde optimale verdeling bereiken zonder de tussenresultaten van DP te hoeven bewaren. @fig:allocatiealgoritmen illustreert het verschil tussen beide algoritmen aan de hand van een vereenvoudigd voorbeeld.

![Vergelijking van dynamic programming en greedy allocatie](assets/generated/allocatiealgoritmen.png){#fig:allocatiealgoritmen width=95%}

Een vergelijking van 3.000 kleine configuraties met de oorspronkelijke DP-implementatie en uitputtende enumeratie leverde dezelfde verdelingen en afwijkingsscores op. Op basis hiervan is het oorspronkelijke allocatiealgoritme vervangen.

@tbl:allocatiebenchmark toont de mediane uitvoertijden van vijf lokale metingen per scenario met dezelfde invoergegevens.

| Perioden | Tijdslots | DP (ms) | Greedy (ms) |
|---:|---:|---:|---:|
| 3 | 48 | 1,302 | 0,032 |
| 10 | 600 | 149,994 | 1,014 |
| 30 | 1.800 | 1.508,835 | 8,161 |

: Vergelijking van beide allocatiealgoritmen {#tbl:allocatiebenchmark}

Deze metingen hebben uitsluitend betrekking op het allocatiealgoritme, niet op het volledige planningsproces.

Medewerkers kunnen de gegenereerde planning bekijken voordat zij deze bevestigen. Tijdens de bevestiging genereert en valideert de applicatie de planning opnieuw aan de hand van de actuele configuratie. Hiermee voorkomt de applicatie dat een verouderd planningsvoorstel wordt opgeslagen. Publicatie is een afzonderlijke handeling die het evenement beschikbaar maakt voor studenten.

## Deelnemersbeheer en regeneratie {#sec:deelnemersbeheer-en-regeneratie}

Naast het creëren en publiceren van evenementen ondersteunt de applicatie het beheer van bestaande evenementen en hun registraties. Hierbij maakt de applicatie onderscheid tussen wijzigingen aan individuele registraties en wijzigingen aan het volledige schema.

Medewerkers kunnen registraties inzien en filteren, deelnemerslijsten afdrukken en deelnemers registreren, verplaatsen of annuleren, ook buiten de voor studenten geldende registratietermijnen.

Wanneer een tijdslot zijn maximale capaciteit heeft bereikt, kunnen medewerkers deze capaciteit expliciet overschrijden. De applicatie vraagt hiervoor om een aanvullende bevestiging en genereert een ondertekend token dat vijf minuten geldig is. Het token bevat onder andere de identiteit van de medewerker, de betreffende student, de gewenste handeling, het tijdslot en de actuele bezetting en capaciteit.

Bij de bevestiging controleert de applicatie binnen de registratietransactie de geldigheid van het token en vergelijkt de gegevens met de actuele toestand in de database. Hiermee voorkomt de applicatie dat een capaciteitsoverschrijding onder gewijzigde omstandigheden wordt verwerkt. Geblokkeerde tijdslots blijven onbeschikbaar, ook bij een bevestigde capaciteitsoverschrijding.

De applicatie maakt onderscheid tussen wijzigingen aan de metadata, zoals de locatie en registratiedeadlines, en wijzigingen aan het schema. Metadata kan worden gewijzigd zonder de bestaande registratierecords aan te passen. Het verwijderen van een evenement is alleen toegestaan als er geen registratierecords bestaan, inclusief geannuleerde registraties.

Regeneratie van een schema volgt een afzonderlijke procedure. @fig:gerealiseerde-regeneratie illustreert het regeneratieproces en de mogelijke uitkomsten. Bestaande registraties kunnen niet noodzakelijkerwijs worden overgezet naar het nieuwe schema. Zodra de regeneratie start, blokkeert de applicatie alle registratiehandelingen. De medewerker bewerkt vervolgens een afzonderlijke kandidaatconfiguratie, terwijl het oorspronkelijke schema en de registraties intact blijven. Dit voorkomt dat een databasetransactie open blijft staan terwijl de medewerker wijzigingen aanbrengt.

![Gerealiseerde regeneratieprocedure met transactiegrenzen](assets/generated/gerealiseerde_regeneratie.png){#fig:gerealiseerde-regeneratie width=95%}

Voor de bevestiging toont de applicatie het voorgestelde schema en het aantal registraties dat bij bevestiging wordt verwijderd. Tijdens de bevestiging controleert de applicatie opnieuw de kandidaatconfiguratie, de autorisatie en de actuele toestand.

Na expliciete bevestiging verwijdert de applicatie alle bestaande registraties, vervangt het schema, legt de administratieve handeling vast in de auditregistratie en heft de registratieschorsing op. Al deze handelingen vinden plaats binnen één atomaire databasetransactie.

Wanneer de transactie mislukt, blijven het oorspronkelijke schema en de registraties intact. De registratieschorsing blijft actief totdat de regeneratie succesvol is afgerond, geannuleerd of hersteld. Een geautoriseerde medewerker kan een verlopen of verlaten regeneratiepoging herstellen.

## Gebruikersinterface en ontwerpafwijkingen {#sec:gebruikersinterface-en-ontwerpafwijkingen}

De applicatie biedt afzonderlijke interfaces voor studenten en medewerkers. Beide interfaces tonen de huidige course, gebruiker en rol. Daarnaast gebruiken ze dezelfde regels voor het bepalen van de beschikbaarheid van tijdslots.

De handmatige browsertests tijdens de ontwikkeling hebben geleid tot verschillende verbeteringen, waaronder duidelijkere actieknoppen, extra feedback bij ongeldige invoer en het bij elkaar plaatsen van de waarschuwing en bevestigingsknop voor regeneratie. Deze verbeteringen zijn gebaseerd op observaties tijdens de ontwikkeling. Eindgebruikers hebben de gerealiseerde interface nog niet geëvalueerd.

De interface bevat basismaatregelen voor toegankelijkheid, zoals zichtbare toetsenbordfocus, beschrijvende formulierlabels, tabelkoppen en tekstuele statusindicatoren naast kleurgebruik.

Het ontwerp beschrijft het gebruik van Brightspace UI Web Components en een interactieve planningspreview. Tijdens de implementatie is gekozen voor het behouden van de bestaande Django-templates, HTML en CSS om de implementatiecomplexiteit binnen de beschikbare tijd te beperken.

De applicatie genereert de preview van het schema op de server. Medewerkers kunnen de configuratie aanpassen en een nieuwe preview genereren, maar kunnen individuele tijdslots niet interactief aanpassen binnen de preview.

@fig:studenteninterface en @fig:medewerkersinterface tonen de gerealiseerde interfaces voor studenten en medewerkers.

![Gerealiseerde studenteninterface](assets/images/student.png){#fig:studenteninterface width=95%}

![Gerealiseerde medewerkersinterface](assets/images/medewerker.png){#fig:medewerkersinterface width=95%}
