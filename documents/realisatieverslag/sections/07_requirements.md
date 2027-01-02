# Evaluatie van requirements {#sec:evaluatie-requirements}

## Requirementdekking {#sec:requirementdekking}

De POC is beoordeeld aan de hand van de oorspronkelijke requirements en prioriteiten die zijn vastgesteld in het analyseverslag [@vanderzande2026analyse]. De evaluatie maakt onderscheid tussen realisatie en validatie. Een requirement kan volledig gerealiseerd zijn, terwijl de validatie beperkt is door de beschikbare testomgeving of het ontbreken van een evaluatie door eindgebruikers.

@tbl:requirementdekking toont de resultaten per MoSCoW-prioriteit. De volledige beoordeling, inclusief de onderbouwing en beperkingen per requirement, is opgenomen in @sec:requirementmatrix.

| Prioriteit | Totaal | Realisatie volledig | Deels | Open | Validatie geslaagd | Gedeeltelijk | Niet getest |
|---|---:|---:|---:|---:|---:|---:|---:|
| Must | 25 | 19 | 6 | 0 | 16 | 9 | 0 |
| Should | 14 | 9 | 5 | 0 | 9 | 5 | 0 |
| Could | 7 | 1 | 3 | 3 | 1 | 3 | 3 |
| Totaal | 46 | 29 | 17 | 3 | 26 | 17 | 3 |

: Realisatie en validatie van requirements {#tbl:requirementdekking}

Alle Must-requirements zijn ten minste gedeeltelijk gerealiseerd. De resterende beperkingen hebben voornamelijk betrekking op de integratie binnen de bestaande Hanze-omgeving, privacy en security, en validatie door eindgebruikers.

## Gedeeltelijk gerealiseerde en openstaande requirements {#sec:openstaande-requirements}

De lokale LTI-integratie toont aan dat de applicatie een geverifieerde gebruikersidentiteit, rol en coursecontext kan verkrijgen en gebruiken. De daadwerkelijke integratie met Brightspace en de SSO-omgeving van de Hanze is nog niet gevalideerd. NRPS is niet geïmplementeerd, waardoor het deelnemersbeheer beperkt blijft tot bekende courseleden.

De applicatie bevat privacy- en securitymaatregelen, waaronder coursegebonden toegangsbeperkingen en dataminimalisatie. Deze maatregelen zijn lokaal getest, maar moeten nog worden beoordeeld bij het gebruik van daadwerkelijke persoonsgegevens en de integratie met externe systemen. Daarnaast blijven de bevindingen uit @sec:technische-reviews aandachtspunten voor verdere ontwikkeling.

Medewerkers kunnen evenementen configureren en publiceren via de gebruikersinterface, zonder technische interventie. Deze workflow is handmatig getest. Of medewerkers deze taken ook zelfstandig kunnen uitvoeren, is nog niet geëvalueerd met eindgebruikers.

Technische fouten, zoals fouten tijdens een LTI-launch, worden vastgelegd in de applicatielogs. Daarnaast houdt de applicatie een audittrail bij van wijzigingen aan registraties en evenementen. Hierbij wordt vastgelegd wie welke handeling heeft uitgevoerd, op welk onderdeel en op welk moment. Aanmeldingen worden nog niet opgenomen in deze audittrail. Monitoring en alarmering voor het bewaken van de werking en beschikbaarheid van de applicatie zijn nog niet geïmplementeerd.

Drie `Could`-requirements zijn niet geïmplementeerd: herbruikbare evenementstructuren, het gefaseerd vrijgeven van tijdslots en het beperken van evenementen tot specifieke groepen of secties. Deze functionaliteit heeft tijdens de ontwikkeling van de POC geen prioriteit gekregen.

## Productievoorwaarden en overige requirements {#sec:productievoorwaarden}

De vijf Won't-requirements zijn niet geïmplementeerd, conform de oorspronkelijke scope van de POC.

Aan de aanvullende maatwerkspecifieke requirement (NF-MA-04) is voldaan. De architectuur maakt onderscheid tussen de presentatie-, integratie- en datalaag, zoals beschreven in het implementatiehoofdstuk.

Aan de productievoorwaarden is nog niet volledig voldaan. Het eigenaarschap en de verantwoordelijkheid voor het onderhoud moeten nog worden vastgesteld. Ook moeten de privacyquickscan en de goedkeuring van de Brightspace-integratie nog plaatsvinden. De noodzaak van een verwerkersovereenkomst is afhankelijk van de uiteindelijke afspraken over hosting en beheer. Daarnaast moeten bewaartermijnen voor registratiegegevens worden vastgesteld.

De technische keuzes zijn gedocumenteerd in het ontwerp- en realisatieverslag. De operationele documentatie en de overdracht van de applicatie aan een toekomstige technische eigenaar vragen nog aandacht. Een schone installatie vanuit een nieuwe checkout moet nog worden geverifieerd.
