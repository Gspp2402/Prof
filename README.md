# Studio da libri con Claude Code

## Requisiti
Claude Code (abbonamento o crediti API), Python 3, libri già convertiti con MinerU.
Per convertire i PDF in Markdown su Kaggle c'è il notebook del repo
[pdf2md](https://github.com/Gspp2402/pdf2md): l'uscita ha i segnaposto `<!-- pagine A-B -->`.

## Appunti del professore (ex Integratore)
Metti i .md in `esami/<esame>/fonti/dispense/` (pagine marcate `<!-- pagina N -->`), poi:

    /prof ENS --integra modello MA, pag 36
    /prof ENS --integra --help

Risultati in `esami/<esame>/output/`.

## Dubbi al volo
`/prof --lazy <domanda>`: risposte brevi su dubbi e formule, senza leggere le fonti.

## Disegni
Skill `disegno` (matplotlib) e `anatomy` (copia da Integratore, indipendente dall'originale).
Usano l'ambiente conda `prof`, da creare una volta: `conda env create -f environment.yml`.

## Nuovo esame
1. `cp -r esami/_modello esami/segnali`
2. Scrivi `programma.md`, metti i .md in `fonti/dispense/`, `fonti/libri/`, `fonti/appunti/` e `fonti/esercizi/`.
3. Controlla la divisione, poi eseguila:

       python3 scripts/dividi.py esami/segnali/fonti/libri/libro.md esami/segnali/capitoli/libri/libro --prova
       python3 scripts/dividi.py esami/segnali/fonti/libri/libro.md esami/segnali/capitoli/libri/libro

4. Apri `claude` in questa cartella e scrivi:
   - "usa indicizzatore sui primi 2 capitoli di segnali" (verifica a mano, poi gli altri)
   - "usa pianificatore per segnali"
   - `/prof segnali <argomento>`  (aggiungi `ripasso` per la sintesi)

## Se qualcosa non va
- Scansioni: jpg, png o pdf (converti le foto HEIC in jpg). Dopo `conda activate prof`, apri
  `claude` e scrivi "usa trascrittore su <file>". Controlla i [?] e [illeggibile] prima di indicizzare.
- Capitoli sbagliati: usa `--regex` (vedi `dividi.py --help`).
- Rifare un documento: cancella le sue cartelle in `capitoli/` e `indice/`, poi rigenera il piano.
- Limite del piano raggiunto: rilancia l'indicizzazione; i capitoli già fatti vengono saltati.
