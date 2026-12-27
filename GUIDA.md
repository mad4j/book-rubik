# Risolvere il cubo di Rubik

Metodo a strati per principianti: si completa prima la faccia **bianca**, poi il
secondo strato e infine la faccia **gialla**.

## Notazione

Ogni lettera indica la faccia da ruotare di un quarto di giro in senso orario,
guardando quella faccia:

| ![U](icons/notation-U.svg) | ![D](icons/notation-D.svg) | ![R](icons/notation-R.svg) | ![L](icons/notation-L.svg) | ![F](icons/notation-F.svg) | ![y](icons/notation-y.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **U** sopra | **D** sotto | **R** destra | **L** sinistra | **F** fronte | **y** tutto il cubo |

Nelle icone le frecce scure indicano gli strati che si muovono. Un apice (`R'`)
inverte il verso, un `2` (`U2`) significa mezzo giro:

| ![R'](icons/notation-R'.svg) | ![U2](icons/notation-U2.svg) |
|:-:|:-:|
| **R'** | **U2** |

I **centri** non si spostano mai: decidono il colore di ogni faccia. Un *bordo*
ha due colori, un *angolo* ne ha tre.

Nelle figure del cubo (generate con
[VisualCube](https://cube.rider.biz/visualcube.php)) il grigio scuro indica ciò
che in quel momento non conta. Salvo diversa indicazione il giallo è sopra, il
blu davanti e il rosso a destra.

---

## 1. Croce bianca

Tieni il **bianco sotto**. Porta i quattro bordi bianchi al loro posto, in modo
intuitivo: anche il secondo colore di ogni bordo deve coincidere con il centro
laterale.

Obiettivo (nella figura il cubo è capovolto per mostrare il bianco):

![Croce bianca completata](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=dwdwwwdwddrddrdddddgddgddddddddydddddoddodddddbddbdddd)

Suggerimento: porta il bordo nello strato superiore, sopra il centro del suo
secondo colore, e tienilo di fronte.

Se il bianco guarda in alto:

![Bordo davanti in alto con il bianco sopra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddyddwdddddrddrddbddbdddddddwwwdwdddddoddodddddgddgd)

| ![F2](icons/notation-F2.svg) |
|:-:|
| **F2** |

Se il bianco guarda verso di te:

![Bordo davanti in alto con il bianco di fronte](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddyddbdddddrddrddwddbdddddddwwwdwdddddoddodddddgddgd)

| ![U'](icons/notation-U'.svg) | ![R'](icons/notation-R'.svg) | ![F](icons/notation-F.svg) | ![R](icons/notation-R.svg) |
|:-:|:-:|:-:|:-:|
| **U'** | **R'** | **F** | **R** |

## 2. Angoli bianchi

Porta un angolo bianco nello strato superiore, esattamente sopra la sua
destinazione, e tienilo **davanti a destra**. Ripeti la sequenza finché entra al
suo posto con il bianco sotto (al massimo 5 volte):

![Angolo bianco sopra la sua destinazione, davanti a destra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddydddrwdddrddrrddbdbdbbdwwdwwwwwwddddodoooddddgdggg)

| ![R](icons/notation-R.svg) | ![U](icons/notation-U.svg) | ![R'](icons/notation-R'.svg) | ![U'](icons/notation-U'.svg) |
|:-:|:-:|:-:|:-:|
| **R** | **U** | **R'** | **U'** |

Se un angolo è nello strato inferiore ma sbagliato, esegui la sequenza una volta
per estrarlo.

Obiettivo, il primo strato completo (cubo capovolto):

![Primo strato completato](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=wwwwwwwwwrrrdrddddgggdgddddddddyddddooododdddbbbdbdddd)

## 3. Secondo strato: il *Carpiato*

Scegli nello strato superiore un bordo **senza giallo**. Ruota `U` finché il suo
colore laterale coincide con il centro sottostante, poi ruota tutto il cubo (`y`)
per averlo di fronte. Ora guarda il colore che ha sopra.

### Carpiato a destra (il colore sopra è quello del centro destro)

![Bordo blu e rosso da inserire a destra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddyddrdddddrrrrrdbdbbdbbbwwwwwwwwwdddoooooodddgggggg)

| ![U](icons/notation-U.svg) | ![R](icons/notation-R.svg) | ![U'](icons/notation-U'.svg) | ![R'](icons/notation-R'.svg) | ![U'](icons/notation-U'.svg) | ![F'](icons/notation-F'.svg) | ![U](icons/notation-U.svg) | ![F](icons/notation-F.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **U** | **R** | **U'** | **R'** | **U'** | **F'** | **U** | **F** |

### Carpiato a sinistra (il colore sopra è quello del centro sinistro)

![Bordo blu e arancione da inserire a sinistra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddyddoddddrrrrrrdbddbbbbbwwwwwwwwwdddoodooodddgggggg)

| ![U'](icons/notation-U'.svg) | ![L'](icons/notation-L'.svg) | ![U](icons/notation-U.svg) | ![L](icons/notation-L.svg) | ![U](icons/notation-U.svg) | ![F](icons/notation-F.svg) | ![U'](icons/notation-U'.svg) | ![F'](icons/notation-F'.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **U'** | **L'** | **U** | **L** | **U** | **F** | **U'** | **F'** |

Se un bordo è nel secondo strato ma sbagliato, esegui un Carpiato verso quel
lato per estrarlo.

Obiettivo, i primi due strati:

![Primi due strati completati](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=ddddydddddddrrrrrrdddbbbbbbwwwwwwwwwdddoooooodddgggggg)

## 4. Croce gialla: la *Cassaforte*

| ![F](icons/notation-F.svg) | ![R](icons/notation-R.svg) | ![U](icons/notation-U.svg) | ![R'](icons/notation-R'.svg) | ![U'](icons/notation-U'.svg) | ![F'](icons/notation-F'.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **F** | **R** | **U** | **R'** | **U'** | **F'** |

Guarda dall'alto quali bordi hanno il giallo in su (ignora gli angoli). Il lato
in basso nello schema è quello di fronte a te.

| Punto | Elle | Linea | Croce |
|:-:|:-:|:-:|:-:|
| ![Punto](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=ddddyddddddddddddddddddddddddddddddddddddddddddddddddd) | ![Elle](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dydyyddddddddddddddddddddddddddddddddddddddddddddddddd) | ![Linea](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dddyyydddddddddddddddddddddddddddddddddddddddddddddddd) | ![Croce](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dydyyydydddddddddddddddddddddddddddddddddddddddddddddd) |
| Esegui, ottieni la Elle | Tienila così, esegui, ottieni la Linea | Tienila orizzontale, esegui, ottieni la Croce | Fatto! |

## 5. Bordi gialli: *Tutto a sinistra*

Ruota `U` finché almeno due bordi coincidono con i centri laterali.

- **Tutti e quattro:** passa al punto 6.
- **Due vicini:** ruota tutto il cubo (`y`) per averli **dietro e a destra**,
  poi esegui l'algoritmo.
- **Due opposti:** esegui l'algoritmo una volta e ricomincia il punto 5.

Viste dall'alto, con il fronte in basso. Sui lati sono colorati solo i bordi che
coincidono con il centro:

| Due vicini | Due opposti | Tutti e quattro |
|:-:|:-:|:-:|
| ![Bordi corretti dietro e a destra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dydyyydyddrdddddddddddddddddddddddddddddddddddgddddddd) | ![Bordi corretti davanti e dietro](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dydyyydydddddddddddbddddddddddddddddddddddddddgddddddd) | ![Tutti i bordi corretti](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&view=plan&fc=dydyyydyddrddddddddbdddddddddddddddddoddddddddgddddddd) |

| ![R](icons/notation-R.svg) | ![U](icons/notation-U.svg) | ![R'](icons/notation-R'.svg) | ![U](icons/notation-U.svg) | ![R](icons/notation-R.svg) | ![U2](icons/notation-U2.svg) | ![R'](icons/notation-R'.svg) | ![U](icons/notation-U.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **R** | **U** | **R'** | **U** | **R** | **U2** | **R'** | **U** |

## 6. Posizione degli angoli gialli: il *Ping Pong*

Cerca un angolo già al posto giusto, cioè con gli stessi tre colori dei centri
vicini (anche se ruotato). Tienilo **davanti a destra** ed esegui l'algoritmo una
o due volte, finché tutti gli angoli sono al loro posto. Se nessun angolo è
giusto, eseguilo una volta e cerca di nuovo.

![Angolo giallo al posto giusto davanti a destra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=dydyyydyyrrdrrrrrrdbbbbbbbbwwwwwwwwwdodoooooodgdgggggg)

| ![U](icons/notation-U.svg) | ![R](icons/notation-R.svg) | ![U'](icons/notation-U'.svg) | ![L'](icons/notation-L'.svg) | ![U](icons/notation-U.svg) | ![R'](icons/notation-R'.svg) | ![U'](icons/notation-U'.svg) | ![L](icons/notation-L.svg) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **U** | **R** | **U'** | **L'** | **U** | **R'** | **U'** | **L** |

## 7. Orientamento degli angoli gialli: la *Trottola*

1. Tieni il giallo sopra e **non cambiare più la faccia frontale**.
2. Con un angolo da orientare davanti a destra, ripeti la sequenza finché il suo
   giallo guarda in alto (2 o 4 volte).
3. Ruota **solo `U`** per portare lì il prossimo angolo da orientare e ripeti.
4. Alla fine allinea l'ultimo strato con `U`.

Esempio di angolo da orientare, davanti a destra:

![Angolo giallo da orientare davanti a destra](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=yygyyyyybyryrrrrrrbbrbbbbbbwwwwwwwwwooooooooorgggggggg)

| ![R'](icons/notation-R'.svg) | ![D'](icons/notation-D'.svg) | ![R](icons/notation-R.svg) | ![D](icons/notation-D.svg) |
|:-:|:-:|:-:|:-:|
| **R'** | **D'** | **R** | **D** |

> Durante la Trottola il cubo sembrerà disfatto: è normale. Completa sempre la
> sequenza e tornerà a posto dopo l'ultimo angolo.

Cubo risolto:

![Cubo risolto](https://cube.rider.biz/visualcube.php?fmt=svg&size=150&bg=t&fc=yyyyyyyyyrrrrrrrrrbbbbbbbbbwwwwwwwwwoooooooooggggggggg)
