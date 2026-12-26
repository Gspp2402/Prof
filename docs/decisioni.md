# Registro delle decisioni

## ADR-1: niente RAG vettoriale
Alternative: RAG, contesto lungo, indice gerarchico. Scelto l'indice gerarchico con ricerca
testuale: si studiano sezioni intere, è leggibile e correggibile a mano, senza dipendenze.
Conseguenza: un riassunto può omettere un tema (mitigato da Grep nel pianificatore).

## ADR-2: divisione con uno script
Operazione meccanica: deterministica e senza consumo di token. Dipende dai titoli di MinerU.

## ADR-3: professore come skill, non subagente
Deve dialogare con lo studente nella conversazione principale.

## ADR-4: modelli
Haiku per l'indice (volume alto), Sonnet per il piano (richiede giudizio).
Rivedere se gli indici risultano poveri.

## ADR-5: un ambiente conda per progetto
Alternativa: riusare l'ambiente di GenZ Smart AI. Scartata: spostare o cambiare un progetto
romperebbe gli altri. Scelto `environment.yml` per progetto (prof, integratore).
Conseguenza: spazio su disco duplicato; versioni non bloccate oltre Python 3.12.

## ADR-6: l'integratore è un'opzione di /prof
Alternative: progetto separato; unione. Scelta l'unione: un solo comando e un solo ambiente.
Le regole stanno in `.claude/skills/prof/integra.md`, lette solo con --integra.
La vecchia cartella Integratore non è stata cancellata; le modifiche là non arrivano qui.

## ADR-7: fonti separate per tipo
`fonti/{dispense,libri,appunti}`: hanno affidabilità e scopo diversi.
Le dispense fissano programma e notazione, i libri la correttezza, gli appunti i dubbi.
Sostituisce i percorsi `appunti/` e `libri/` di ADR-6.

## ADR-8: scansioni trascritte da un subagente con visione
Alternativa: MinerU anche per il manoscritto (non verificato su questo materiale).
Scelto `trascrittore` (Sonnet): la trascrizione è fedele, separata dall'originale e correggibile.
Conseguenza: consuma più token del testo; possibili errori di lettura, specie nelle formule.
