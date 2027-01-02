# Realisatieaanpak {#sec:realisatieaanpak}

## Ontwikkelproces

De requirements en het technisch ontwerp vormden de basis voor de ontwikkeling van de POC. De implementatie volgde een ontwikkelplan bestaande uit zeven blokken, zoals weergegeven in @tbl:realisatieblokken. De MoSCoW-prioritering gaf richting aan welke functionaliteit binnen de beschikbare tijd werd geïmplementeerd.

| Blok | Onderwerp |
|---|---|
| 0 | Voorbereiding |
| 1 | Technisch fundament |
| 2 | Datamodel, identiteit en coursecontext |
| 3 | Kernregistratie |
| 4 | Evenementen en planning |
| 5 | Deelnemersbeheer |
| 6 | Integratie en validatie |

: Realisatieblokken {#tbl:realisatieblokken}

Bij het bepalen van de volgorde van de ontwikkelblokken is rekening gehouden met technische risico's en afhankelijkheden. Zo vond vroeg in het ontwikkelproces onderzoek plaats naar de LTI-integratie in combinatie met de geselecteerde technologieën. De ontwikkeling van de studentenregistratie ging vooraf aan die van de planningsgenerator, door gebruik te maken van vooraf aangemaakte fictieve evenementen en tijdslots. Hierdoor konden de registratieregels en data-integriteit onafhankelijk van de planningsfunctionaliteit worden getest.

Azure Boards is gebruikt om zicht te houden op de openstaande werkzaamheden. De realisatieblokken zijn als features opgevoerd en opgedeeld in werkitems. In sommige gevallen zijn de werkitems verder opgedeeld in taken. Voor versiebeheer is gebruikgemaakt van Git in combinatie met Azure Repos. Het ontwikkelproces is opgedeeld in kleine, logisch samenhangende wijzigingen. Vanaf 1 januari 2027 geldt een feature freeze.

## Ontwikkelomgeving en technologie

In aansluiting op het technisch ontwerp gebruikt de applicatie Django en PostgreSQL. Compatibiliteit, onderhoudbaarheid en ondersteuningsperioden vormden de basis voor de keuze voor Python 3.14, Django 5.2 LTS, PostgreSQL 18 en Psycopg 3. Hierbij is gekeken naar de ondersteuning van de verschillende versies van Django en PostgreSQL [@djangoReleasePolicy; @postgresqlVersionPolicy].

Docker Compose biedt een lokale ontwikkelomgeving waarin Django en PostgreSQL in afzonderlijke containers draaien. Het gebruik van PostgreSQL tijdens de ontwikkeling maakt het mogelijk om databasespecifiek gedrag te testen.

Het beheer van afhankelijkheden gebeurt met uv en een lockfile. Dit legt de pakketversies vast en ondersteunt reproduceerbare builds. Azure Pipelines maakt eveneens gebruik van de Docker-configuratie voor het bouwen van de applicatie en het uitvoeren van automatische controles en tests bij iedere push naar de main-branch.

## Kwaliteitsborging tijdens ontwikkeling

Geautomatiseerd testen vormde een integraal onderdeel van het ontwikkelproces. Hierbij lag de nadruk op bedrijfsregels, autorisatie, data-integriteit en uitzonderingssituaties. Registratietests controleren onder andere dat een student na het verstrijken van de annuleringsdeadline niet meer kan annuleren, maar tot de sluitingsdeadline nog wel van tijdslot kan wisselen. Leesbaarheid en onderhoudbaarheid vormden eveneens belangrijke criteria voor de implementatie van code en algoritmen. De CI-pipeline bevatte geen afzonderlijke linter of geautomatiseerde meting van de testdekking.

Binnen dit project was één ontwikkelaar betrokken. ChatGPT diende als sparringpartner en ondersteunde de technische afwegingen, het opstellen van codevoorstellen en het ontwikkelen van tests. Het doel hiervan was onder andere het versnellen van het ontwikkelproces. De ontwikkelaar bleef verantwoordelijk voor het beoordelen van de voorstellen, het implementeren en testen van wijzigingen en het committen van de code.

Daarnaast is Codex in afzonderlijke sessies ingezet voor technische reviews van de realisatieblokken 2 tot en met 6. Deze AI-gestuurde reviews boden aanvullende technische controles bij afwezigheid van andere ontwikkelaars. Relevante bevindingen hebben geleid tot correcties en aanvullende regressietests.

Per realisatieblok is de voortgang beoordeeld aan de hand van de requirements en acceptatiecriteria. Hierbij vormden de uitgevoerde tests en functionele controles de basis voor de technische validatie.
