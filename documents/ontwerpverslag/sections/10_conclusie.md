# Conclusie

## Belangrijkste ontwerpbeslissingen

De voorgestelde Sign-Up Tool gebruikt één webapplicatie met een scheiding tussen presentatie, logica en data. Brightspace levert de gebruikersidentiteit en coursecontext via LTI 1.3, terwijl de applicatie zelf de autorisatie controleert. Medewerkers configureren beschikbaarheidsperiodes, die de generator vervolgens vertaalt naar tijdslots, pauzes en buffers. Het datamodel staat één registratie per student per evenement toe. Een vergrendelingsmechanisme op `Event`-niveau voorkomt conflicterende wijzigingen. Medewerkers kunnen een planning vervangen via een gecontroleerde regeneratieprocedure. Deze procedure blokkeert tijdelijk registratiehandelingen en vereist expliciete bevestiging voordat de bestaande planning wordt vervangen.

## Beperkingen en aandachtspunten voor realisatie

Het ontwerp vormt de basis voor de POC, maar verschillende punten moeten nog worden onderzocht. Hieronder vallen onder andere de Brightspace-deployment, rolmapping, integratie via een iframe en het gebruik van NRPS. Tijdens de implementatie moeten we het planningsalgoritme, gelijktijdige registraties en het herstel van een onderbroken regeneratie testen. Daarnaast moet de Hanze de bewaartermijnen voor gegevens nog vaststellen voordat de applicatie echte studentgegevens kan verwerken. Het realisatieverslag beschrijft welke onderdelen zijn geïmplementeerd, hoe deze zijn getest en waar het uiteindelijke resultaat afwijkt van het ontwerp.