
Blok 0 — Projectvoorbereiding
- Repository en bestaande Azure DevOps-inrichting bekijken.
- Requirements en acceptatiecriteria overnemen in een voortgangsoverzicht.
- Realisatieblokken vastleggen in Azure Boards.
- Structuur voor projectdocumentatie en ontwikkelaantekeningen aanmaken.
- Beschikbaarheid van een Brightspace-testomgeving vaststellen.

Blok 1 — Technisch fundament
- Django-project initialiseren.
- PostgreSQL inrichten.
- Lokale ontwikkelomgeving inrichten, bij voorkeur reproduceerbaar met Docker Compose.
- Omgevingsvariabelen en configuratie inrichten.
- Basisstructuur van de applicatie opzetten.
- Testframework configureren.
- Eerste werkende test uitvoeren in de Azure Pipeline.
- Basisinstallatie-instructies schrijven.
Resultaat: een werkende applicatie met databaseverbinding en automatische tests.

Blok 2 — Datamodel en gebruikerscontext
- Django-modellen implementeren op basis van de ERD's.
- Databaserelaties, constraints en migraties realiseren.
- Fictieve test- en demonstratiedata aanmaken.
- Interne gebruikersidentiteit en coursecontext implementeren.
- Rollen en autorisatie implementeren.
- Gesimuleerde Brightspace-context beschikbaar maken.
Resultaat: een gebruiker kan de applicatie openen als student of medewerker binnen een specifieke course.

Blok 3 — Kernregistratieproces
We gebruiken in eerste instantie vooraf aangemaakte evenementen en tijdslots.
- Evenementen en beschikbare tijdslots weergeven.
- Registreren, wijzigen en annuleren.
- Deadlines afdwingen.
- Dubbele registraties voorkomen.
- Capaciteitscontrole.
- Atomaire transacties en event-level locking.
- Eigen registratie tonen.
- Privacy en autorisatie testen.
Acceptatiecriteria: AC-03, AC-04, AC-05, AC-06, AC-09, AC-10 en AC-11.

Resultaat: de belangrijkste registratieflow werkt van begin tot eind, onafhankelijk van de planningsgenerator.
Blok 4 — Evenementbeheer en planning
- Evenementen configureren.
- Dagen en beschikbaarheidsperiodes beheren.
- Planningsgenerator implementeren.
- Vaste tijdslotduur en vast aantal tijdslots.
- Pauzes, lunchpauzes en buffers.
- Planningspreview en bevestiging.
- Publicatie van evenementen.
- Tijdslots blokkeren en vrijgeven.
Acceptatiecriteria: AC-01, AC-02 en AC-13.

Dit is waarschijnlijk het meest complexe functionele blok. Ik zou de generator als afzonderlijke, goed testbare service realiseren en beginnen met een eenvoudig geldig schema, waarna we de optimalisatieregels toevoegen.
Blok 5 — Medewerkersfunctionaliteit
- Deelnemersoverzichten.
- Handmatig registreren, wijzigen en verwijderen.
- Geautoriseerde capaciteitsoverschrijding.
- Auditregistratie.
- Gecontroleerde regeneratie.
- Afdrukken en exporteren.
Acceptatiecriteria: AC-07, AC-08 en AC-12.

Blok 6 — Integratie en eindvalidatie
- LTI 1.3-integratie afronden en testen.
- Iframe-weergave en alternatief in een apart venster testen.
- Brightspace UI Web Components toepassen en controleren.
- Gebruikersscenario's volledig doorlopen.
- Negatieve testscenario's uitvoeren.
- Requirements en acceptatiecriteria definitief beoordelen.
- Bevindingen en beperkingen vastleggen.
De technische haalbaarheid van LTI en de beschikbaarheid van een Brightspace-testomgeving onderzoeken we overigens al in blok 0 en 1. Dat risico mogen we niet doorschuiven naar de laatste dagen.

Blok 7 — Oplevering
- Installatie vanuit een schone checkout testen.
- Demonstratiedata en demonstratiescenario voorbereiden.
- Technische documentatie afronden.
- Gebruikersdocumentatie afronden.
- Definitieve versie vastleggen met een Git-tag.
- Realisatieverslag afronden.
- Verantwoordingsverslag afronden.
- Onderlinge consistentie van alle verslagen controleren.