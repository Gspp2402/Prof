---
name: disegno
description: Figure, grafici, GIF e video per spiegare i concetti studiati, con matplotlib o con la skill anatomy. Usare da /prof quando serve un disegno o quando lo studente lo chiede.
---
## Ambiente
Prima di usare matplotlib, ffmpeg o anatomy:

```bash
eval "$(/home/giuseppe/Programmi/miniconda3/bin/conda shell.bash hook)"
conda activate prof
```

L'ambiente `prof` è definito in `environment.yml` alla radice del progetto. Se non esiste, chiedi di eseguire
`conda env create -f environment.yml`. Non usare ambienti di altri progetti e non installare pacchetti senza dirlo.
Manim non funziona: usa matplotlib.animation.

## Strumenti
- Grafici, spettri, schemi: matplotlib. GIF e video: matplotlib.animation + ffmpeg.
- Figura fisica o interattiva: skill anatomy, solo su richiesta. Passa sempre --out a capture.mjs.

## Stile (esempio: esempio/fig5.png e fig5.py)
- Una sola idea per figura, pochissimo testo, circa 5 nodi al massimo.
- Tratto spesso, caratteri grandi, molto spazio bianco, 2 colori.
- Calcola le curve dalle formule; scrivi in didascalia i valori scelti.
- Stessa notazione del libro. Testi in italiano.

## Uscita
Salva in esami/<esame>/figure/<argomento>/ sia lo script sia il risultato.
Guarda il PNG (per i video, alcuni fotogrammi) prima di consegnarlo e correggi i difetti.
