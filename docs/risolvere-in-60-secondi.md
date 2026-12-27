# Risolvere il cubo di Rubik in 60 secondi

Guida al metodo **CFOP semplificato**: croce, primi due strati a coppie (F2L) e
ultimo strato in quattro passi. Serve già saper risolvere il cubo: in caso
contrario parti dalla
[guida per principianti](https://github.com/mad4j/book-rubik/blob/main/GUIDA.md).

## Tabella di marcia

| Fase | Cosa fai | Tempo | Totale |
|:-|:-|:-:|:-:|
| 1. Croce | 4 bordi bianchi | 7 s | 7 s |
| 2. F2L | 4 coppie angolo + bordo | 28 s | 35 s |
| 3. OLL | tutto il giallo sopra, in 2 passi | 10 s | 45 s |
| 4. PLL | pezzi al loro posto, in 2 passi | 12 s | 57 s |

Restano 3 secondi di margine. L'ispezione iniziale (fino a 15 secondi) non
conta.

## Notazione

Le icone sono quelle dell'[immagine della notazione](notation-icons.webp): le
frecce **scure** indicano gli strati che si muovono, le tracce grigie quelli
fermi. Un apice (`'`) inverte il verso, un `2` è un mezzo giro.

| ![U] | ![D] | ![R] | ![L] | ![F] |
|:-:|:-:|:-:|:-:|:-:|
| `U` sopra | `D` sotto | `R` destra | `L` sinistra | `F` fronte |
| ![Rw] | ![Fw] | ![M] | ![y] | ![R'] |
| `Rw` due strati a destra | `Fw` due strati davanti | `M` strato centrale, come `L` | `y` tutto il cubo, come `U` | `R'` al contrario |

Tieni sempre il **giallo sopra** e il **bianco sotto**. Le immagini del cubo
mostrano il blu davanti e il rosso a destra; nelle viste dall'alto il fronte è
in basso. Il grigio indica ciò che in quel momento non conta.

---

## 1. Croce (7 s)

![Croce bianca completata, vista con il bianco sopra](diagrams/croce-bianca.svg)

Solo in questa immagine il cubo è capovolto, per mostrare il bianco: il blu resta
davanti, ma il rosso passa a sinistra.

- Falla **sotto**, senza capovolgere il cubo.
- Durante l'ispezione pianifica tutti e quattro i bordi (di solito bastano 8
  mosse).
- Visti dall'alto, in senso antiorario, i centri laterali sono **blu, rosso,
  verde, arancione**: inserisci i bordi nel giusto ordine tra loro e allineali
  alla fine con `D`.

Quattro inserimenti da avere nelle dita, per portare un bordo davanti in basso.

### Sopra, bianco in alto

![Bordo davanti in alto con il bianco sopra](diagrams/croce-sopra-bianco-alto.svg)

`F2`

![F2]

### Sopra, bianco davanti

![Bordo davanti in alto con il bianco davanti](diagrams/croce-sopra-bianco-davanti.svg)

`U' R' F R`

![U'] ![R'] ![F] ![R]

### Nel mezzo, bianco a destra

![Bordo davanti a destra con il bianco a destra](diagrams/croce-mezzo-bianco-destra.svg)

`F`

![F]

### Nel mezzo, bianco davanti

![Bordo davanti a destra con il bianco davanti](diagrams/croce-mezzo-bianco-davanti.svg)

`D R' D'`

![D] ![R'] ![D']

---

## 2. F2L: i primi due strati a coppie (28 s)

Invece di inserire prima gli angoli e poi i bordi, inserisci **insieme** un
angolo bianco e il bordo che gli sta sopra. Porta entrambi nello strato
superiore, ruota `U` per ottenere uno dei casi qui sotto ed esegui.

Gli esempi riempiono lo spazio davanti a destra.

### Pezzi separati, bianco a destra

![Angolo con il bianco a destra e bordo dietro](diagrams/f2l-separati-bianco-destra.svg)

`R U R'`

![R] ![U] ![R']

### Pezzi separati, bianco davanti

![Angolo con il bianco davanti e bordo a sinistra](diagrams/f2l-separati-bianco-davanti.svg)

`F' U' F`

![F'] ![U'] ![F]

### Coppia unita, bianco davanti

![Coppia unita con il bianco davanti](diagrams/f2l-coppia-bianco-davanti.svg)

`U R U' R'`

![U] ![R] ![U'] ![R']

### Coppia unita, bianco a destra

![Coppia unita con il bianco a destra](diagrams/f2l-coppia-bianco-destra.svg)

`U' F' U F`

![U'] ![F'] ![U] ![F]

### Bianco in alto (esempio)

Prima separa e riaccoppia i pezzi (`R U2 R' U'`), poi inserisci (`R U R'`).

![Angolo con il bianco in alto e bordo a destra](diagrams/f2l-bianco-alto.svg)

`R U2 R' U' R U R'`

![R] ![U2] ![R'] ![U'] ![R] ![U] ![R']

### Trucchi

- **Spazio davanti a sinistra:** usa le mosse speculari, per esempio `L' U' L`
  (![L'] ![U'] ![L]).
- **Spazi dietro:** porta lo spazio davanti con `y` o `y'`.
- **Pezzo bloccato nel posto sbagliato:** estrailo con `R U R'` (spazio davanti
  a destra), poi risolvi la coppia.

---

## 3. OLL: tutto il giallo sopra (10 s)

### Passo 1: la croce gialla

Guarda solo i **bordi** con il giallo in alto. Se è già una croce, passa oltre.

#### Linea

![Linea gialla orizzontale](diagrams/oll-linea.svg)

Tienila orizzontale. `F R U R' U' F'`

![F] ![R] ![U] ![R'] ![U'] ![F']

#### Elle

![Elle gialla con i bordi davanti e a destra](diagrams/oll-elle.svg)

Tieni i due bordi gialli davanti e a destra. `Fw R U R' U' Fw'`

![Fw] ![R] ![U] ![R'] ![U'] ![Fw']

#### Punto

![Solo il centro giallo](diagrams/oll-punto.svg)

È la sequenza della Linea seguita da quella della Elle.
`F R U R' U' F' Fw R U R' U' Fw'`

![F] ![R] ![U] ![R'] ![U'] ![F'] ![Fw] ![R] ![U] ![R'] ![U'] ![Fw']

### Passo 2: gli angoli gialli

Conta gli angoli con il giallo in alto, poi ruota `U` finché il cubo è
**identico** alla figura (guarda anche il giallo sui lati).

#### Sune (1 angolo, davanti a sinistra)

![Sune](diagrams/oll-sune.svg)

`R U R' U R U2 R'`

![R] ![U] ![R'] ![U] ![R] ![U2] ![R']

#### Antisune (1 angolo, dietro a destra)

![Antisune](diagrams/oll-antisune.svg)

`R U2 R' U' R U' R'`

![R] ![U2] ![R'] ![U'] ![R] ![U'] ![R']

#### H (0 angoli, gialli a coppie a sinistra e a destra)

![H](diagrams/oll-h.svg)

`R U R' U R U' R' U R U2 R'`

![R] ![U] ![R'] ![U] ![R] ![U'] ![R'] ![U] ![R] ![U2] ![R']

#### Pi (0 angoli, coppia gialla solo a sinistra)

![Pi](diagrams/oll-pi.svg)

`R U2 R2 U' R2 U' R2 U2 R`

![R] ![U2] ![R2] ![U'] ![R2] ![U'] ![R2] ![U2] ![R]

#### Fari (2 angoli dietro, coppia gialla davanti)

![Fari](diagrams/oll-fari.svg)

`R2 D R' U2 R D' R' U2 R'`

![R2] ![D] ![R'] ![U2] ![R] ![D'] ![R'] ![U2] ![R']

#### T (2 angoli a destra)

![T](diagrams/oll-t.svg)

`Rw U R' U' Rw' F R F'`

![Rw] ![U] ![R'] ![U'] ![Rw'] ![F] ![R] ![F']

#### Papillon (2 angoli in diagonale)

![Papillon](diagrams/oll-papillon.svg)

`F' Rw U R' U' Rw' F R`

![F'] ![Rw] ![U] ![R'] ![U'] ![Rw'] ![F] ![R]

> Non li conosci ancora tutti? Ruota `U` ed esegui il Sune: entro due volte
> puoi arrivare a un Sune, a un Antisune o alla faccia completa.

---

## 4. PLL: ogni pezzo al suo posto (12 s)

### Passo 1: gli angoli

Cerca i **fari**: due angoli con lo stesso colore sullo stesso lato. Se ci sono
su tutti i lati, gli angoli sono già a posto. Le frecce mostrano i pezzi che si
scambiano.

#### T-perm: un solo paio di fari

![Fari a sinistra: si scambiano i due angoli di destra](diagrams/pll-t.svg)

Metti i fari a sinistra. `R U R' U' R' F R2 U' R' U' R U R' F'`

![R] ![U] ![R'] ![U'] ![R'] ![F] ![R2] ![U'] ![R'] ![U'] ![R] ![U] ![R'] ![F']

#### Y-perm: nessun faro

![Nessun faro: si scambiano due angoli in diagonale](diagrams/pll-y.svg)

`F R U' R' U' R U R' F' R U R' U' R' F R F'`

![F] ![R] ![U'] ![R'] ![U'] ![R] ![U] ![R'] ![F'] ![R] ![U] ![R'] ![U'] ![R'] ![F] ![R] ![F']

### Passo 2: i bordi

Ruota `U` finché gli angoli coincidono con i centri. Poi, se un lato è
completo, mettilo **dietro** ruotando tutto il cubo (`y`).

#### Ua: il bordo davanti va a destra

![Tre bordi da ruotare: davanti va a destra](diagrams/pll-ua.svg)

`M2 U M U2 M' U M2`

![M2] ![U] ![M] ![U2] ![M'] ![U] ![M2]

#### Ub: il bordo davanti va a sinistra

![Tre bordi da ruotare: davanti va a sinistra](diagrams/pll-ub.svg)

`M2 U' M U2 M' U' M2`

![M2] ![U'] ![M] ![U2] ![M'] ![U'] ![M2]

#### H: scambi tra bordi opposti

![Scambi davanti-dietro e sinistra-destra](diagrams/pll-h.svg)

`M2 U M2 U2 M2 U M2`

![M2] ![U] ![M2] ![U2] ![M2] ![U] ![M2]

#### Z: scambi tra bordi vicini

![Scambi davanti-sinistra e dietro-destra](diagrams/pll-z.svg)

Ruota tutto il cubo (`y`) finché il bordo davanti ha il colore del lato
sinistro. `M' U M2 U M2 U M' U2 M2 U'`

![M'] ![U] ![M2] ![U] ![M2] ![U] ![M'] ![U2] ![M2] ![U']

Cubo risolto:

![Cubo risolto](diagrams/risolto.svg)

---

## Come arrivare a 60 secondi

| Traguardo | Cosa allenare |
|:-:|:-|
| 2:00 | Metodo per principianti senza guardare la guida |
| 1:30 | OLL e PLL in due passi (15 algoritmi), uno al giorno |
| 1:15 | F2L a coppie |
| 1:00 | Croce pianificata in ispezione e sguardo in avanti |

Ordine consigliato per gli algoritmi: Linea, Elle, Sune, Antisune, T-perm,
Y-perm, Ua, Ub, H, Z e infine gli altri casi degli angoli gialli.

- **Gira in modo continuo, non di scatto:** le pause costano più delle mosse
  lente.
- **Guarda avanti:** mentre inserisci una coppia cerca già la successiva.
- **Evita le rotazioni del cubo:** ogni `y` fa perdere tempo.
- **Usa le dita:** spingi `U` con l'indice destro e `U'` con l'indice sinistro,
  senza cambiare presa.
- **Cronometra:** su [csTimer](https://cstimer.net) trovi mescolate casuali e
  medie. Valuta la media di 12 risoluzioni, non il tempo migliore.

<!-- Diagrammi del cubo (diagrams/, generati da scripts/genera_diagrammi_guida.py) -->

<!-- Icone delle mosse (icons/, generate da scripts/genera_icone.py) -->

[U]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-U.svg
[U']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-U%27.svg
[U2]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-U2.svg
[D]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-D.svg
[D']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-D%27.svg
[R]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-R.svg
[R']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-R%27.svg
[R2]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-R2.svg
[Rw]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-Rw.svg
[Rw']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-Rw%27.svg
[L]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-L.svg
[L']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-L%27.svg
[F]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-F.svg
[F']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-F%27.svg
[F2]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-F2.svg
[Fw]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-Fw.svg
[Fw']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-Fw%27.svg
[M]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-M.svg
[M']: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-M%27.svg
[M2]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-M2.svg
[y]: https://raw.githubusercontent.com/mad4j/book-rubik/main/icons/notation-y.svg
