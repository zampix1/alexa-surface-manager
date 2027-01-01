# Verifica del pannello di Alexa Surface Manager

## Fase 26S · Pannello e schermate della 0.2.0

Le undici immagini del [manuale](MANUALE_UTENTE_IT.md) mostrano il pannello
di **0.2.0** con dati fittizi. Le schermate sono state acquisite in
Chrome con risposte simulate, senza accedere a un account Amazon.

- **Casa** mostra sia la modalità locale sia il primo accesso dopo il collegamento.
- **Dispositivi** distingue un riferimento mancante dalla Lampada da lettura
  presente in HA e in Alexa ma assegnata a stanze diverse.
- **Stanze** mostra una simulazione. La sequenza successiva illustra proposta,
  verifica e risultato dello spostamento dallo Studio alla Biblioteca.
- **Luci composte e Strumenti** mostrano l’abbinamento, la lettura dopo il
  taglio dell’alimentazione e la ricerca di un comando.

Il collaudo locale ha aperto 18 schermate a 320, 380 e 1.366 pixel.
Non sono emersi pulsanti senza nome, testi dei controlli tagliati o
scorrimento orizzontale della pagina nei casi esaminati. A 320, 390, 850
e 1.210 pixel il tema di HA ha prevalso sul tema del dispositivo.
Rimuovendo la preferenza è tornato il tema di sistema.

I test calcolano il contrasto tra i colori principali del testo e gli sfondi
in entrambi i temi e verificano il bordo dei campi di ricerca. Le prove di
recupero includono la lettura fallita, un confronto scaduto, il doppio tocco
su **Avvia analisi completa** e una risposta incerta dopo una modifica simulata.
La [matrice dei comandi](MATRICE_COMANDI_IT.md) descrive i risultati attesi.
Per le letture reali del catalogo vedi la fase 26N.

## Fase 26N · Pannello su Home Assistant OS

Nella vista **Dispositivi**, scegli **Collegamento a Home Assistant** per
controllare i riferimenti di Alexa rispetto all’installazione aperta.
Un catalogo condiviso tra due installazioni può contenere riferimenti
che esistono solo sull’altra. Prima di rimuovere una voce, verifica quale
installazione l’ha esposta.

| Filtro | Significato |
| --- | --- |
| Entità trovata | Home Assistant restituisce lo stato dell’entità. Questo da solo non conferma che il dispositivo risponda ai comandi. |
| Entità non disponibile | Home Assistant la segnala come indisponibile oppure la conosce nel registro ma manca uno stato corrente. |
| Entità non trovata | Alexa indica un’entità di Home Assistant che qui manca sia negli stati sia nel registro. |
| Collegamento da verificare | ASM ha un riferimento ma mancano dati affidabili per verificarlo. |
| Nessun riferimento HA | ASM non identifica un riferimento a Home Assistant per questa voce. |

In precedenza la sola presenza di un identificativo bastava a includere
la voce tra quelle collegate. Ora la scheda e il filtro usano lo stesso
criterio. **Azzera filtri** ripristina l’elenco. Il conteggio delle entità
mancanti nelle stanze considera le appartenenze ai gruppi. Può differire
dal conteggio dei dispositivi nell’intero catalogo.

### Prove nel frontend HA

- Installato `446c3ac`, riprodotta la discrepanza e ripetute le prove con
  la correzione. Chrome ha caricato il pannello dalla barra laterale con
  un amministratore. Dopo il ricaricamento e il ritorno dalle impostazioni
  di HA era visibile un solo pannello. **Casa** ha verificato la sessione Amazon esistente,
  letto il catalogo e confrontato le assegnazioni.
- Provati ricerca, filtri, scheda, modifica, ritorno ai risultati e apertura
  della procedura per le luci composte. Verificati anche stanze, attività,
  strumenti e passaggio tra le due viste. Le cinque simulazioni per ogni
  gruppo non hanno inviato richieste ai servizi di ASM.
- Provata una rinomina fino all’ultima finestra di conferma. **Annulla**
  cancella il testo di conferma e disabilita l’esecuzione. Dopo aver
  svuotato la coda, una nuova lettura e il confronto degli inventari
  hanno confermato nomi e appartenenze invariati.
- Le richieste anonime a dati, riepilogo e azioni hanno ricevuto HTTP 401.
  L’utente standard del laboratorio era disabilitato. La prova con un
  utente standard attivo è stata eseguita separatamente su Core isolato.

### Prove con dati sintetici

Chrome ha verificato tutti e cinque i filtri su schermi da 320, 380 e
1.366 pixel, compresi ritorno alla lista, filtri combinati e azzeramento.
Superate anche le prove su 18 schermate a ogni larghezza, 61 collegamenti
a due larghezze, cataloghi su più pagine, 20 simulazioni vocali, 29 scenari
di coda, 3 esiti incerti e 30 casi di recupero dagli errori.

## Fase 26M · Apertura dalla barra laterale

Il pannello usa la sessione corrente tramite `hass.fetchWithAuth`. Chi apre
direttamente la pagina HTML riceve l’indicazione di usare la barra laterale.
Il modulo accetta soltanto la lettura dei dati e l’invio delle azioni di ASM
sullo stesso sito. Il server controlla i permessi a ogni richiesta.

- **Chrome isolato** con risposte simulate a 380 e 1280 pixel. Dopo gli
  errori 401 e 403, **Riprova** ha riaperto il pannello con una lettura.
  Il cambio utente ha sostituito la pagina. La pagina precedente ha perso
  la possibilità di inviare richieste. Verificato anche un invio JSON.
- **Home Assistant Core isolato** con accesso anonimo, utente standard e
  amministratore. Solo l’amministratore ha letto riepilogo e dati. Con
  un’azione inesistente ha ricevuto un errore di validazione. Dopo la
  rimozione di ASM anche le due risorse statiche hanno restituito 404.
- **Report** con prefissi sovrapposti, orari identici e percorsi non validi.
  Una scansione raccoglie fino a otto file recenti per tipo. In caso di
  cartella non accessibile, il pannello indica dove correggerla.

Il test del browser usa una pagina di prova che riproduce il collegamento
al frontend di HA. La verifica su Core controlla separatamente registrazione,
permessi e risposte HTTP. Nessuna modifica alle installazioni in uso.

## Fase 24F

**26 dicembre 2026 · Pannello della beta.3 pubblicata.** Dopo
[l'aggiornamento tramite Marketplace](MATRICE_SERVIZI_14A_IT.md#fase-24f)
il pannello servito da Home Assistant coincide con quello del pacchetto
pubblico. Prima del riavvio veniva ancora servita la beta.2. Chi vede
**Panoramica** dopo il riavvio può [controllare la vista scelta](USO_QUOTIDIANO_IT.md#vista-guidata).

Superate le 22 suite Chromium, inclusi i 29 casi di stress. Sul pannello
prelevato dopo il riavvio abbiamo ripetuto queste prove con dati di
primo accesso da un Core vuoto e risposte simulate.

| Prova | Risultato |
|---|---|
| Primo accesso a 320, 380 e 1.366 pixel | Istruzioni per configurare Alexa Media Player e ripetere il controllo. Nessuna scrittura. |
| Dieci scenari di errore per larghezza | Tutte le 30 prove superate. |
| Tre risposte perse durante rinomina o spostamento | Il controllo dello stato non ripete la modifica. Se manca il riscontro, il pannello propone una nuova lettura. |

Nel Core isolato abbiamo verificato anche 16 letture simultanee,
12 tentativi di ripetere lo stesso invio, conferme legate all'utente,
sessioni scadute e interruzioni della rete prima e dopo la scrittura.
Nessuna modifica duplicata. Sono prove automatiche e riproducibili.

## Fase 24C

**26 dicembre 2026 · Primo accesso e recupero dagli errori.** Prova
guidata da scenari con profili del browser vuoti e dati sintetici.
Abbiamo valutato quali indicazioni vede chi non conosce ASM e quale
azione può compiere senza duplicare una modifica. Resta utile osservare
una persona al primo utilizzo senza suggerimenti.

| Problema riprodotto | Correzione | Verifica |
|---|---|---|
| Il primo caricamento poteva fallire lasciando i comandi senza dati | Mostrare una sola istruzione e un pulsante per riaprire il pannello. Attesa massima di 20 secondi per la richiesta iniziale. | Due clic ravvicinati fanno una sola lettura dei dati salvati. Nessun comando ad Alexa. |
| Dopo una lettura fallita, un controllo precedente ancora valido poteva far saltare la verifica dell'accesso | Al tentativo successivo in **Casa** ricontrollare la sessione e distinguere l'accesso a Home Assistant da quello ad Alexa. | Solo su richiesta, nuova verifica e poi lettura. Il confronto rimane indisponibile finché manca l'elenco completo. |
| Un secondo caricamento poteva cancellare l'avviso di invio interrotto | Conservare l'avviso nella stessa scheda fino a una lettura completa e attuale, quando lo spazio di sessione è disponibile. | L'avviso sopravvive a più ricaricamenti e a una lettura fallita. Dopo la lettura occorre ancora controllare il dispositivo. |
| Il pannello poteva suggerire di riprovare anche quando il risultato era già visibile | Separare la risposta ricevuta all'invio dallo stato letto dopo. Offrire una nuova lettura se manca il riscontro. | Rinomina già applicata, rilettura iniziale interrotta e spostamento riuscito con risposta finale persa. Una sola scrittura per passaggio. |

Le 22 suite Chromium includono i 29 casi di stress già esistenti, tre
prove di modifica con risposta persa e dieci scenari ripetuti a 320,
380 e 1.366 pixel. I dieci scenari coprono rete interrotta, pagina HTML
al posto dei dati, risposta malformata, accesso mancante, errori 401,
403, 404 e 503, ricaricamento dopo un invio e lettura fallita del catalogo.
Le risposte di Alexa erano simulate. Abbiamo poi ripetuto i nuovi casi
sull'HTML servito dal laboratorio. Con la risposta di un Core vuoto,
senza Alexa Media Player, **Casa** propone **Apri le integrazioni** e
**Ricontrolla configurazione**. Verificati anche l'uso da tastiera e
l'assenza di scritture alle tre larghezze.

Per ripetere la prova, apri **Casa** con un profilo vuoto e segui la
[matrice dei comandi](MATRICE_COMANDI_IT.md#fase-24c). Usa un ambiente di
prova con risposte simulate. Interrompi la connessione dopo la modifica e
prima della risposta. Controlla che l'esito originale rimanga incerto,
che l'eventuale rilettura usi dati correnti e che il numero di scritture
resti invariato. In caso di spostamento controlla entrambe le stanze.

## Fase 24B

**26 dicembre 2026 · Installazione e aggiornamento.** Prima del riavvio
il pannello della beta.2 era ancora in memoria, anche dopo la sostituzione
dei file. Al nuovo avvio il pannello servito dal Core di prova coincideva
con quello della beta.3, sia dopo l'aggiornamento sia dopo l'installazione
pulita. L'inventario e la sessione salvati restavano consultabili come
storico, senza confermare lo stato attuale dell'account.

In **Configura** abbiamo riaperto e salvato le opzioni della beta.2 tramite
il modulo nativo di Home Assistant. Con la correzione, due nomi che
differiscono solo per gli spazi iniziali o finali restano distinti.
Il percorso personalizzato dei report rimane invariato.

Ripetute le 20 suite Chromium con dati sintetici, inclusi i 29 casi di
stress. Verificati anche la preferenza di vista salvata nella beta.2 e
il primo accesso con un profilo vuoto. La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-24b)
descrive le prove separate del Marketplace e i limiti del catalogo locale.

## Fase 24A

**Candidato `0.1.0-beta.3` · Dati sintetici e servizi simulati.**
Le 20 suite nel browser sono passate in sequenza. In una prima esecuzione
parallela cinque suite di modifica hanno superato il tempo massimo di
attesa. Ripetendo le stesse prove una alla volta, con i limiti originali,
il problema non si è ripresentato. Le prove concorrenti all'interno di
ogni scenario sono rimaste attive.

| Percorso | Verifiche |
|---|---|
| Primo accesso e aggiornamento della pagina | Passaggio dal pannello beta.2 alla pagina candidata, con preferenza assente, classica o guidata. Nessuna chiamata di modifica al caricamento. |
| Orientamento | 18 schermate a 320, 380 e 1366 pixel di larghezza. Ricerca estesa, secondo blocco del catalogo, nomi duplicati e ritorno alla scheda. |
| Modifiche | 12 casi di rinomina, aggiunta e rimozione nelle due viste. Per lo spostamento, interruzione prima della rimozione se manca la conferma della destinazione. |
| Coda e ripristino | Ripetuti tutti i 29 casi della fase 22C, inclusi doppi clic, invio interrotto, conflitti, sessione scaduta e risposte fuori ordine. |
| Luci composte | Riepilogo e scheda mostrano l'ultimo riscontro separatamente dal relè. Dopo un errore delle regole la scheda consente di riprovare. Il modulo non preseleziona come lampadina una luce già composta. |
| Identità del dispositivo | Un dispositivo esterno con lo stesso ID di un'entità HA resta esterno e non eredita gli avvisi di quell'entità. |

Questo passaggio tra pagine riguarda il browser. L'installazione tramite
Marketplace e il caricamento dopo riavvio sono prove distinte della fase 24B.

## Fase 23D

**18 dicembre 2026 · Pannello con dati simulati.** Nel modulo per le luci
composte abbiamo verificato che la scelta **ASM con verifica tramite Home
Assistant** invii `ha_state` al solo servizio di anteprima. Cambiare metodo
invalida la proposta precedente. Il modulo ricorda le scelte per lampadina.
Il servizio di esecuzione resta fuori dal catalogo dei comandi del pannello.
Le prove non inviano comandi a dispositivi reali.

## Fase 22C

**16 dicembre 2026 · 29 scenari in Chromium con risposte simulate.**
Per ripetere le prove con un solo account basta aprire due schede.
Le [verifiche su Core](MATRICE_SERVIZI_14A_IT.md#fase-22c) coprono anche i
servizi chiamati direttamente.

| Prova | Risultato atteso e verificato |
|---|---|
| Annullare la bozza da una scheda mentre l’altra mostra la conferma | Il dialogo si chiude, la conferma si svuota e la vecchia selezione non può partire. |
| Ricaricare prima della conferma | La selezione richiede una nuova anteprima. |
| Ricaricare durante l’invio o perdere la risposta | Il pannello segnala l’incertezza e non ripete il comando. Rileggere l’elenco e verificare il dispositivo. |
| Interrompere uno spostamento | Se manca la verifica dell’aggiunta, la rimozione non parte. Se il dispositivo compare in entrambe le stanze, verificare la destinazione prima di rimuoverlo dalla stanza di partenza. |
| Lasciare scadere la sessione o l’anteprima | L’esecuzione si ferma. Ripristinare la sessione interessata o ripetere l’anteprima. |
| Premere più volte un comando o ritardare la prima risposta | Nessun invio ripetuto dalla stessa conferma. Una lettura vecchia non sostituisce i risultati più recenti. |

Un cambio di nome fra aggiunta e rimozione può lasciare il dispositivo
in entrambe le stanze. ASM evita di rimuovere un dispositivo che non
corrisponde più all’anteprima. Le due operazioni restano distinte.

## Fase 22B

**16 dicembre 2026 · Passaggio dalla beta.2 alla revisione di sviluppo.**
Per i file caricati dopo il riavvio e le autorizzazioni verificate su
Home Assistant vedi la [matrice del collaudo](MATRICE_SERVIZI_14A_IT.md#fase-22b).
Le prove seguenti usano Chromium con risposte sintetiche.

- **Preferenze.** A 1366 e 380 pixel abbiamo aperto il pannello della
  beta.2 e ricaricato la stessa pagina con il nuovo codice. Senza una
  scelta salvata compare **Casa**. Preimpostando la vista classica o
  quella guidata il pannello rispetta la scelta. La beta.2 non offriva
  questo selettore. Le due preferenze simulano un browser già usato
  con le revisioni di sviluppo.
- **Coda.** Nei sei passaggi il pannello ha scartato vecchi comandi
  completi, conferme ed esiti salvati nel browser. Nessuna azione è
  partita al caricamento.
- **Clic ripetuti.** Tre scenari con otto sequenze di 32 tentativi
  ciascuna, per un totale di 768 attivazioni richieste. Ogni anteprima
  è partita una volta e l’annullamento ha lasciato le stanze invariate.
  Dopo la conferma abbiamo osservato una sola aggiunta, una lettura,
  una sola rimozione e una seconda lettura. Se la prima lettura non
  conferma l’aggiunta, la rimozione dalla stanza di origine resta bloccata.

Superate 18 suite nel browser e 1.120 prove Python. Sette test richiedono
file privati esclusi dall’esportazione e uno richiede permessi di lettura
diversi da quelli della piattaforma di prova. Il collaudo automatico
lascia aperta la verifica di comprensibilità con una persona al primo uso.

## Fase 22A

**16 dicembre 2026 · Pannello e documentazione.** La guida illustrata
segue una lampada dallo Studio alla Biblioteca. Le otto schermate sono
state acquisite nel browser con dati sintetici. Il controllo usa il
pannello assemblato dai file dell'integrazione.

| Prova | Risultato atteso e verificato |
|---|---|
| Aprire una modifica dalla scheda | La tastiera parte da **Operazione**. Se si cambia dispositivo, **Torna alla scheda iniziale** indica che si tornerà al primo. |
| Selezionare un altro gruppo dopo avere scritto un nome | Il nome proposto per il primo gruppo viene cancellato. Quello nuovo rimane durante la digitazione. |
| Aprire l'elenco della sessione precedente | L'elenco resta consultabile. La modifica del dispositivo e la rinomina del gruppo richiedono una lettura aggiornata. |
| Leggere i messaggi nei due temi | Controllati il prefisso della nuova luce e sette indicatori di rischio ed esito. Contrasto minimo misurato di 5,08 a 1 nel tema chiaro e 6,21 a 1 nel tema scuro. |
| Seguire lo spostamento dall'editor ad Attività | Un solo esito riassume i due passaggi. Provati anche l'annullamento della conferma e la gestione di una risposta incerta. |

Provate finestre di 320, 380 e 1366 pixel. Il controllo del contrasto
riguarda gli elementi elencati. Il collaudo con risposte simulate non
misura il comportamento fisico delle lampade o la comprensione di una
persona al primo utilizzo. L’installazione di riferimento prima della
22A era quella della [fase 21H](#fase-21h).

Sono passati 1.116 test Python e 16 suite nel browser. Sette test richiedono
file privati assenti dal progetto pubblico e un test sui permessi viene
saltato sulla piattaforma usata. Le prove locali non avviano i flussi
HACS e Hassfest su GitHub.

### Controllo dei documenti

Il manuale utente di 18 pagine include il glossario e la scheda rapida.
Il riferimento di 24 pagine ha l'indice alfabetico dei servizi e la
matrice delle operazioni che possono scrivere. Controllate le 42 pagine
renderizzate, le destinazioni dei collegamenti, i segnalibri, i metadati
e la corrispondenza tra le sorgenti Markdown e i PDF.

## Fase 21H

**16 dicembre 2026 · Primo utilizzo senza conoscere i servizi.**
Abbiamo ripercorso le cinque destinazioni guidate e le nove sezioni
classiche chiedendoci quale informazione cercare, cosa farà il pulsante
e come tornare indietro. Le prove sono automatizzate. Resta da osservare
una persona che usa il pannello per la prima volta senza suggerimenti.

| Punto di confusione | Correzione | Prova |
|---|---|---|
| Una modifica sembrava immediata | Otto simulazioni spiegano cosa accadrebbe. Le voci informative indicano dove procedere. | Verificate tutte le 61 voci in entrambe le viste, compresa la ricerca senza accenti. |
| Il controllo mancava ma compariva uno zero verde | Configurazione e compatibilità aprono il dettaglio pertinente con un primo passo. I contatori usano solo valori presenti. | Confrontati un controllo assente e un risultato con zero avvisi. Verificata la destinazione dei pulsanti. |
| La stanza era cambiata dopo la simulazione | Il vecchio risultato scompare. La scheda riporta alla stanza e la simulazione spiega le esclusioni. | Cambiata la revisione del catalogo durante la prova. |
| Relè o lampadina risultavano esposti solo in una pagina successiva | Il modulo usa anche le pagine caricate per lo stesso inventario e segnala eventuali lacune. | Duplicato nella seconda pagina di un elenco sintetico di 319 dispositivi. Escluso il riuso dei vecchi dati dopo l'aggiornamento. |
| Una rilettura confermava la stanza, ma Attività suggeriva di riprovare | Il pannello conserva l'incertezza iniziale e riporta la posizione verificata. **Vedi ultimo esito** porta al risultato. | Provati un singolo spostamento, una coda mista e la presenza in entrambe le stanze. |
| Cambiando report si poteva leggere l'anteprima sbagliata | Il risultato deve corrispondere alla selezione e al report restituito. | Invertito l'ordine di due risposte e simulato un cambio di revisione. |

### Verifiche della fase 21H

- **Dati sintetici.** 18 schermate a 320, 380 e 1366 pixel, comprese
  scheda, modifica, abbinamento e simulazione. Nessuna chiamata a servizi
  durante l'esplorazione. 15 suite nel browser e 1.112 test Python
  superati. Sette test richiedono file privati esclusi dal progetto
  pubblico e uno dipende dai permessi del sistema operativo.
- **Laboratorio.** Verificati 54 file installati e il contenuto del
  pannello servito. Da un profilo nuovo a 380 pixel abbiamo eseguito
  [le tre letture](MATRICE_SERVIZI_14A_IT.md#fase-21h), aperto una scheda,
  ritrovato la ricerca, simulato le luci e aperto Attività e i due
  collegamenti di Strumenti. Nessuna modifica inviata ad Alexa.
- **Confronto.** A parità di risposte del laboratorio, i cinque compiti
  [misurati nella fase 21G](#cinque-compiti-al-primo-accesso) richiedono
  ancora 11 azioni nella vista guidata e 15 nella classica. Nessun errore
  del componente nei log al termine delle prove.

Il laboratorio ha accesso al catalogo Alexa ma non conosce tutti gli
stati della casa. Una simulazione con stato sconosciuto resta da verificare
con l'Echo. Il conteggio degli avvisi non misura i comandi vocali falliti.

## Fase 21G

**16 dicembre 2026 · Scelta della vista iniziale.** La vista guidata
parte da **Casa** e propone una prima azione chiara, **Leggi dispositivi
e stanze**. Le destinazioni indicano dove trovare una luce, una stanza o
l'esito di una modifica. Chi ha scelto esplicitamente **Vista classica**
la ritrova nello stesso browser. Se il salvataggio locale è bloccato si
può cambiare vista per la pagina aperta.

### Cinque compiti al primo accesso

Confronto sul pannello servito dal laboratorio. Abbiamo riprodotto le
risposte reali delle stesse tre letture in profili separati, a 1366 e 380
pixel, invertendo l'ordine delle viste. I conteggi coincidono a entrambe
le larghezze. Contiamo un clic, una selezione o la compilazione di un
campo come un'azione. Restano fuori la predisposizione della vista, le
attese e i ritorni alla pagina iniziale fra compiti.

| Obiettivo | Classica | Guidata |
|---|---:|---:|
| Leggere il catalogo e confrontare le stanze | 2 | 2 |
| Cercare per identificativo e aprire la scheda | 2 | 2 |
| Scegliere una stanza e simulare il comando sulle tapparelle | 6 | 4 |
| Aprire il modulo di una luce composta | 3 | 2 |
| Consultare gli esiti con il menu delle sezioni classiche già espanso | 2 | 1 |
| **Totale** | **15** | **11** |

Il percorso classico per la luce composta usa la ricerca negli strumenti.
La differenza misura questi percorsi precisi. Non misura il tempo che una
persona impiega a trovare un comando. La vista guidata mantiene accessibili
i comandi tecnici in **Strumenti**. La classica resta disponibile con un
solo pulsante.

### Ambiguità corrette

- Al primo accesso, i contatori vuoti e le istruzioni sui report non
  competono più con il primo passo. Se manca Alexa Media Player, il
  pannello indica dove configurarlo.
- Dopo la lettura, un'analisi mai avviata non fa sembrare vecchio il
  catalogo appena ottenuto. Il confronto delle stanze ha un esito dedicato.
  Rimangono visibili le segnalazioni di letture parziali o precedenti.
- Una bozza si può scartare. **Annulla** nella conferma finale conserva
  la proposta. Dopo una modifica verificata la scheda indica come
  preparare l'operazione inversa. Una simulazione di recupero non la esegue.
- **Attività** distingue le bozze dall'ultimo risultato. **Rileggi le
  stanze** aggiorna ciò che si sa delle due stanze senza ripetere lo
  spostamento o trasformare il primo esito incerto in un successo.

### Copertura e limiti

In una prova separata a 380 pixel il browser ha eseguito dal pannello
installato le tre richieste reali di accesso, lettura e confronto tramite
un ponte locale limitato a questi comandi. Abbiamo aperto una scheda,
ritrovato la ricerca, simulato lo spegnimento delle luci e consultato
**Attività**. Nessuna modifica inviata ad Alexa.

Per entrambe le viste e larghezze abbiamo verificato i cinque tipi di
comando su ogni stanza disponibile, il ritorno alla ricerca e il blocco
del confronto storico con una sola versione. Inoltre, su dati sintetici,
abbiamo provato primo accesso da tastiera, ricarica, preferenze mancanti,
invalide o bloccate a 320, 380 e 1366 pixel. La prova di spostamento
simulato con conferma annullata richiede 11 azioni in entrambe le viste
partendo dalla ricerca in pagina iniziale.

Questa è una revisione dei percorsi con browser automatizzato. Rimane da
osservare come persone alla prima installazione, senza suggerimenti,
interpretano una differenza di stanza, un comando simulato e un esito
incerto. La prova non misura il riconoscimento vocale di Amazon.

## Fase 21F

**15 dicembre 2026 · Modifiche e ripristini su Alexa.** Due cicli distinti
con un dispositivo virtuale e due gruppi temporanei per ciclo. Un browser
automatizzato ha usato il pannello effettivamente servito dal laboratorio
alle larghezze di 1366 e 380 pixel. Un collegamento locale ha inoltrato
le richieste del pannello a Home Assistant, limitando le scritture alle
proposte previste e ai soli oggetti di prova. Alexa ha eseguito le modifiche.

| Passaggio in vista guidata | Cosa è stato osservato |
|---|---|
| Annullare la conferma | Esc per il gruppo e pulsante Annulla per il dispositivo. Campo svuotato e catalogo invariato, poi nuova conferma esplicita. |
| Rinominare un gruppo e ripristinarne il nome | Stesso gruppo dopo ogni invio. Nel primo ciclo era vuoto, nel secondo conteneva il dispositivo, rimasto assegnato dopo entrambe le rinomine. |
| Rinominare il dispositivo | Identità invariata. Il nuovo nome era disponibile nella ricerca e sulla scheda. |
| Assegnare alla prima stanza | Una sola appartenenza fra le due stanze di prova. |
| Spostare nella seconda stanza | La rilettura intermedia mostrava il dispositivo in entrambe le stanze. La rilettura finale lo mostrava solo nella seconda. |
| Riportare nella prima stanza | Stesso controllo nella direzione opposta. |
| Rimuovere dalla stanza e ripristinare il nome | Dispositivo presente nel catalogo, nome originale e nessuna appartenenza ai gruppi di prova. |
| Ricaricare il pannello | Nessuna azione residua in coda. |

In totale sono state confermate **16 proposte** nella vista guidata.
I quattro spostamenti comprendevano due passaggi ciascuno, per un totale
di **20 anteprime e 20 scritture**. L'assegnazione temporanea a entrambe
le stanze è prevista durante lo spostamento. Il [manuale](MANUALE_UTENTE_IT.md#tornare-alla-situazione-precedente)
spiega come comportarsi se la doppia appartenenza persiste.

### Problemi corretti e limiti della prova

- Con dati sintetici abbiamo riprodotto una falsa verifica su inventari
  piccoli con righe duplicate o conteggi per stanza incoerenti. Ora si
  applicano gli stessi controlli delle letture su più pagine.
- La verifica della destinazione e della rinomina di un gruppo richiede
  la revisione restituita dall'aggiornamento. Una revisione diversa o
  mancante non basta per autorizzare il passaggio successivo.
- Dopo la rinomina il focus va all'esito visibile del gruppo. Dopo
  l'annullamento va al messaggio che conferma il mancato invio.
- La skill Smart Home ha pubblicato i dispositivi virtuali. Creazione
  dei gruppi e pulizia hanno usato i servizi amministrativi di ASM,
  descritti nella [matrice](MATRICE_SERVIZI_14A_IT.md#fase-21f).
  Dopo ogni pulizia tre inventari consecutivi hanno confermato il ritorno
  agli stessi identificativi, nomi, assegnazioni e collegamenti fra gruppi.
  Il collaudo riguarda il catalogo Alexa. Restano da valutare la
  comprensione da parte di utenti nuovi e l'uso vocale su dispositivi fisici.

## Fase 21E

**15 dicembre 2026 · Dalla scheda alla conferma.** Abbiamo ripetuto i
percorsi della fase 21D con inventari sintetici, in vista classica e guidata,
a 380 e 1366 pixel di larghezza. Si contano le interazioni dalla ricerca
alla conferma finale. Un campo compilato conta come un'azione. Il cambio di
vista, i tentativi errati e le prove di annullamento sono misurati a parte.

| Compito | Prima | Adesso | Cosa controllare prima di inviare |
|---|---:|---:|---|
| Rinominare | 10 | 9 | Nome vecchio, nuovo nome e identità del dispositivo |
| Aggiungere | 12 | 11 | La nuova stanza si aggiunge alle precedenti |
| Rimuovere | 10 | 9 | Si perde solo l'appartenenza alla stanza indicata |
| Spostare | 12 | 11 | Prima aggiunta, poi verifica della destinazione e solo dopo rimozione |

Il passaggio risparmiato è l'apertura dei controlli dopo l'anteprima.
Il campo vuoto si apre da solo. Per misurare la comprensione serve ancora
osservare persone al primo utilizzo.

### Controlli ripetibili

1. Dalla scheda prepara uno spostamento. Controlla nome, identità, partenza
   e destinazione. Prima dell'anteprima non si può confermare.
2. Premi **Verifica anteprima**. Prova `execute` o aggiungi uno spazio.
   Solo `EXECUTE` abilita **Apri riepilogo finale**. Torna ai piani e poi
   alla coda. Verifica che la selezione rimanga e il campo sia vuoto.
3. Apri il riepilogo. Il primo controllo attivo è **Annulla**. Verifica
   l'ordine dei passaggi e, nelle code miste, le righe escluse. Premi Esc
   oppure **Annulla**. Nessuna richiesta di esecuzione deve partire.
4. Nelle prove simulate fai scadere l'anteprima a finestra aperta, sostituisci
   la selezione e prova un doppio clic. Un'anteprima scaduta o una selezione
   diversa bloccano l'invio. Un doppio clic non ripete l'operazione.
5. Simula l'aggiunta senza riscontro nella stanza di destinazione. La
   rimozione deve essere saltata. Verifica l'esito prima di riprovare.

La regressione sui gruppi controlla che il riepilogo riporti il nome
precedente anche se la proposta contiene un riferimento a un'entità.
I test sulle scritture usano risposte simulate.

Sul sistema di prova è stata eseguita una vera anteprima di rinomina
di gruppo. Il report indicava `DRY_RUN` e la rilettura ha confermato nomi
e identificativi invariati. Le prove con Esc e **Annulla** hanno usato
il pannello e le risposte del laboratorio riprodotti offline con un codice
di anteprima fittizio. Nessuna richiesta di esecuzione. Vedi la
[matrice dei servizi](MATRICE_SERVIZI_14A_IT.md#fase-21e).

## Fase 21D

**15 dicembre 2026 · Primo utilizzo a confronto.** Partenza con report
vuoti, account Alexa Media Player già configurato, browser senza una
preferenza per la vista. Le prove guidano Chromium attraverso i controlli
visibili. Le richieste di aiuto, i tempi di comprensione e la capacità di
prevedere l'effetto di un pulsante richiedono ancora partecipanti umani.

### Percorsi ripetibili

Ogni clic, compilazione o selezione vale un'azione. Sono esclusi scorrimento,
scelta iniziale della vista, ritorno alla pagina di partenza tra i compiti
e controlli extra sul tasto indietro. Le due larghezze, 1366 e 380 pixel,
hanno prodotto gli stessi conteggi. La colonna centrale usa il codice 21C.

| Obiettivo e punto di arrivo | Classica 21D | Guidata 21C | Guidata 21D |
|---|---:|---:|---:|
| Leggere il catalogo e confrontarlo con HA | 2 | 2 | 2 |
| Cercare per ID dalla pagina iniziale e aprire la scheda | 2 | 3 | 2 |
| Selezionare stanza e tapparelle e leggere la simulazione | 6 | 4 | 4 |
| Aprire il modulo relè e lampadina cercandolo fra gli strumenti classici o partendo da Dispositivi | 3 | 2 | 2 |
| Aprire gli esiti con il menu classico delle sezioni già espanso | 2 | 1 | 1 |
| Cercare una luce e arrivare all'anteprima dello spostamento simulato | 8 | 9 | 8 |
| Stesso percorso fino ad annullare la conferma, totale cumulativo | 12 | 13 | 12 |

La navigazione guidata rende più brevi i percorsi per stanze e attività.
Per cercare un dispositivo o prepararne lo spostamento ora le due viste
richiedono lo stesso numero di azioni. Nella 21D la classica era ancora
predefinita. La [fase 21G](#fase-21g) documenta la scelta successiva.

### Dove si rischiava di sbagliare

| Prova da ripetere | Problema osservato e risultato richiesto |
|---|---|
| Tornare in Casa dopo una ricerca | Un filtro invisibile poteva limitare le segnalazioni. Il testo resta visibile e si può azzerare. |
| Aprire la modifica di una luce dalla scheda | Il campo di ricerca dell'editor era largo 18 pixel in entrambe le viste. Ora misura 296 pixel sul telefono di prova. Rimane selezionato Dispositivi e si può tornare alla scheda. |
| Preparare, simulare, annullare e tornare | La coda deve mostrare l'esito nel punto in cui si lavora, togliere la conferma digitata e conservare la proposta. Il ritorno guidato apre la ricerca. Il pulsante classico indica il ritorno all'editor. |
| Usare una sola lettura o ripetere la stessa | Il confronto resta disattivato. Due versioni distinte lo abilitano. Una verifica saltata con contatori a zero rimane da verificare. Una coppia scelta resta selezionata al ricaricamento se entrambe le versioni esistono. |
| Aprire un vecchio risultato | Sessioni precedenti, operazioni saltate e report non più disponibili sono riconoscibili. Le differenze salvate sono consultabili. I valori lunghi dello storico vanno a capo sul telefono. |
| Cambiare lampadina e poi tornare alla prima | Le opzioni manuali sono separate per lampadina. Gli spazi superflui preservano l'anteprima. Una risposta riferita a un'altra proposta viene scartata. |

### Evidenza e limiti

- **Laboratorio**. Le letture dei servizi ASM e il confronto con HA usano
  l'account già collegato al laboratorio. In memoria il browser riproduce le
  stesse risposte in entrambe le viste per isolare le differenze di
  navigazione. Per ciascuna stanza sono state controllate tutte e cinque
  le famiglie di comandi e le sezioni sui destinatari e sulle esclusioni.
  Il laboratorio non replica gli stati di tutti i dispositivi fisici.
  I relativi avvisi non dimostrano un malfunzionamento del comando vocale.
- **Prove sintetiche**. Catalogo esteso, omonimi, bozze, errori, ripristino
  e spostamento usano dati di prova. In caso di aggiunta dichiarata ma
  assente alla rilettura, ASM salta la rimozione dalla stanza originale.
  Nessuna modifica inviata ad Alexa. Nessun dispositivo azionato.
- **Prossima verifica**. Far provare le viste in ordine alternato senza
  suggerire le voci da premere. Chiedere di distinguere due omonimi,
  prevedere i destinatari, spiegare una proposta e ritrovare l'esito.
  Registrare esito, prima deviazione, aiuto e previsione corretta o errata.
  Per eventuali scritture usare solo oggetti di test dedicati.

Vedi la [matrice dei comandi](MATRICE_COMANDI_IT.md#fase-21d) e il
[percorso per iniziare](USO_QUOTIDIANO_IT.md#vista-guidata).

## Fase 21C

**15 dicembre 2026 · Navigazione facoltativa.** La prima apertura mantiene
la vista classica. Il passaggio alla [vista guidata](USO_QUOTIDIANO_IT.md#vista-guidata)
è reversibile. La [matrice](MATRICE_COMANDI_IT.md#fase-21c) documenta anche
le varianti che condividono un servizio.

| Verifica | Riscontro |
|---|---|
| Chromium a 1366 e 380 px | Passaggio tra le due viste e ricarica, ricerca, omonimi, ripristino filtri, scheda, luce composta, attività, 61 destinazioni e collegamenti secondari. Nessuna esecuzione all'apertura di una voce. |
| Catalogo sintetico | Cinque famiglie di comandi per stanza con gruppi annidati, aree discordanti, omonimi ed Echo. Prova anche con 254 dispositivi e destinatari nella seconda pagina ritardata. |
| Abbinamento | Scelta da elenchi HA e inserimento manuale, tre ID distinti, template Matter e standard, modalità colore, script mancanti, piano completo e bloccato. |
| Esiti | Filtri di attività, bozze, spostamenti, esiti incompleti e ripristini compatibili. Client simulati per le scritture, compresi rifiuto, annullamento e verifica successiva. |
| Laboratorio | Dopo il riavvio il pannello servito e i 54 file coincidono con il pacchetto. Le API dati, riepilogo e azioni rifiutano l'accesso anonimo. |

**Catalogo autenticato.** Con una cartella temporanea vuota sono stati
eseguiti controllo sessione, lettura, confronto, elenco stanze, report
vocale e analisi estesa. Le risposte sono state riprodotte in memoria
nel pannello con rete intercettata a entrambe le larghezze. Per ogni
gruppo e ognuna delle cinque famiglie, l'insieme dei destinatari stimati
dal pannello coincide con il report vocale. Questo confronto controlla la
coerenza interna di ASM. Le due viste condividono le regole di selezione.

**Limiti.** Il laboratorio non replica i dispositivi fisici dell'impianto.
Gli stati locali mancanti producono avvisi. La simulazione non prova il
riconoscimento della frase da parte di un Echo. L'anteprima standard su
ID sintetici ha prodotto tre frammenti YAML senza installarli. Nessun
comando fisico, modifica del catalogo o recupero reale in questa prova.
Al termine sono stati verificati opzioni, report originali e ID invariati.

## Fase 21B

**15 dicembre 2026 · Primo avvio, ricerca e scheda dispositivo.** Con una
cartella vuota il pannello propone una lettura esplicita, poi il confronto.
L'analisi estesa resta accessibile. L'apertura della scheda non genera
richieste di modifica. Vedi la [matrice dei comandi](MATRICE_COMANDI_IT.md#fase-21b).

| Prova | Risultato verificato |
|---|---|
| Selezione AMP | Suggerimento dell'account disponibile. Indirizzo sconosciuto respinto. Scelta modificabile dalle opzioni. |
| Configurazione avanzata | Sezione richiudibile. Le righe di corrispondenza e il JSON aggiornano la stessa mappa. Il salvataggio respinge modifiche in conflitto. |
| Nessun account, più account, account disabilitato, accesso scaduto, limite di richieste | Il pannello indica come intervenire. Il primo controllo fallito blocca la lettura successiva. Nessun ciclo di richieste nel browser. |
| Ultima lettura precedente al riavvio | Il report resta consultabile. La scheda chiede una nuova lettura prima di consentire la modifica. |
| Ricerca con 319 dispositivi e 322 appartenenze sintetiche | Anche l'ultimo dispositivo è raggiungibile. Funzionano nome HA, alias, ID entità, tipo, area e stanza. Ritorno alla stessa pagina e allo stesso controllo. |
| Allineamento delle stanze | Una mappa esplicita è rispettata. Un vecchio confronto discordante non genera un avviso sulla scheda corrente. |
| Omonimi, nomi lunghi e testo simile a HTML | Le identità ambigue sono consultabili in sola lettura. I nomi sono testo e non allargano la pagina. |
| Dispositivi vocali | Il pannello associa soltanto membri con categoria vocale esplicita nello stesso gruppo. Il nome da solo non identifica un Echo. |
| Cambio inventario o account a scheda aperta | La vecchia scheda non autorizza la modifica. La coda e le conferme esistenti restano necessarie. |

Le prove sintetiche nel browser coprono 1366 e 380 pixel, le nove viste,
gli strumenti, la preparazione delle luci composte e le regressioni della
coda. Le prove con errori HTTP, sessioni scadute e dispositivi simulati non
richiedono di interrompere una sessione Amazon reale.

**Riscontro sul laboratorio.** Core 2026.12.2 espone lo stato delle
integrazioni tramite un valore enumerato. Il primo candidato segnalava AMP
inattivo anche con integrazione caricata. Dopo la correzione, il pannello
ha riconosciuto AMP e verificato la sessione. Riprodotto il caso anche con
un valore enumerato in `test_panel_device_context_21b.py`. I controlli
della [matrice dei servizi](MATRICE_SERVIZI_14A_IT.md#fase-21b) distinguono
letture reali e scritture simulate.

## Fase 21A

**15 dicembre 2026 · Candidato successivo alla beta.2.** Questa verifica
mantiene le nove viste esistenti. I casi seguenti si possono ripetere con
le prove sintetiche in `tests/integration`. I test della coda simulano
anche gli esiti negativi e non inviano modifiche ad Alexa.

| Caso riprodotto | Risultato atteso e verificato |
|---|---|
| 5 rinomine mostrate su 15 filtrate | La prima scelta seleziona 5 proposte. La seconda ne seleziona 15. Il dialogo elenca tutti i nomi e interrompe la conferma se l'elenco è incompleto o la selezione cambia. |
| Proposta con bozza già in coda | La revisione singola conserva la bozza esclusa. Per rivederla insieme occorre una scelta esplicita. Al ripristino serve una nuova anteprima. Le due parti di uno spostamento restano abbinate. |
| Aggiunta accettata ma destinazione assente alla rilettura | Un solo esito incerto e stanza di partenza mantenuta. Dopo la rimozione si ricontrollano entrambe le stanze. Le azioni già tentate escono dalla selezione per evitare ripetizioni involontarie. |
| Anteprima scaduta, anche dopo sospensione | Scadenza visibile. Il dialogo si chiude e la proposta rimane disponibile per una nuova anteprima. Vale il termine più vicino fra quello del piano e quello dell'anteprima. |
| Inventario mancante, incompleto o lettura fallita | Il pannello segnala l'assenza del dato corrente. Un conteggio pari a zero richiede una lettura completa. I risultati precedenti restano nello storico. |
| 20 gestori pronti e 3 da implementare | Inventario e Compatibilità usano le chiavi originali delle metriche. Il supporto tecnico da solo non prova il funzionamento di un dispositivo. |
| 168 versioni distribuite fra più tipi di report | La versione più recente appare per prima. Tutte le 168 righe sono raggiungibili in 7 pagine. Il limite di 8 versioni ricevute per tipo resta visibile. |

**Prove nel browser.** A 1366 e 380 pixel sono stati verificati i percorsi
del pannello, il catalogo, il wizard e le due scelte di selezione. Con 608
dispositivi e 522 gruppi sintetici, una ricerca per ID dalla Panoramica ha
aperto il dispositivo corretto senza avvisi e senza scritture. Le prove
dell'editor includono annullamento, duplicati e riletture incomplete.
Vedi la [matrice dei comandi](MATRICE_COMANDI_IT.md#fase-21a).

**Verifica su Home Assistant Core 2026.12.2.** Dopo il controllo della
configurazione e il riavvio del laboratorio, verificati i 54 file installati,
il contenuto esatto del pannello servito e gli schemi di 60 servizi con 252
campi. Le tre richieste anonime alle API di dati, riepilogo e azioni hanno
ricevuto HTTP 401. Nelle opzioni un indirizzo sconosciuto è stato respinto.

Con AMP autenticato e una cartella di prova vuota, l'inventario iniziale
risultava assente. Due analisi dal pannello hanno poi restituito inventari
completi. Il confronto è passato alla seconda lettura. Verificata anche
la corrispondenza fra azione, file e revisione del report delle stanze.
La [matrice dei servizi](MATRICE_SERVIZI_14A_IT.md#fase-21a) riporta i conteggi.
Ripristinate le opzioni e verificate le impronte dei report preesistenti.
La fase non ha modificato gruppi o dispositivi reali e non misura la
comprensione di comandi vocali.

## Prove precedenti

**Aggiornamento del 15 dicembre 2026.** Le fasi 4–10 riportano prove con
dati sintetici. Le fasi 11–14H includono un collaudo su una seconda istanza
di Home Assistant. Il rilievo iniziale resta in fondo come riferimento.

## Fase 18A

Il pannello **Marketplace** di Home Assistant ha mostrato la revisione
installata, la beta disponibile e il pulsante **Aggiorna**. Dopo la
conferma nel dialogo e il riavvio, la pagina riportava ASM installato
e configurato. Controllati anche il menu delle versioni e l’inclusione
delle versioni preliminari. La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-18a)
distingue questa prova dal primo download eseguito tramite WebSocket.

## Fase 15

Con Chrome a 1366 e 380 pixel abbiamo aperto tutte le nove viste senza
scorrimento orizzontale della pagina. Su ognuna delle due larghezze il
catalogo ha mostrato 61 schede per 59 servizi. Dei 54 pulsanti di scheda,
50 hanno inviato la richiesta simulata prevista. Gli altri quattro hanno
richiesto dati o una selezione preliminare per discovery, piano di regole,
luce composta e ripristino. Verificati anche cinque comandi rapidi.
Nessun invio ha richiesto una scrittura. Il controller interno della luce
composta completa il totale di 60 servizi.

Il wizard e la coda hanno superato le prove separate alle due larghezze,
inclusi dati incompleti, annullamento, conflitto dopo l’anteprima e lettura
parziale. Il [collaudo della beta](MATRICE_SERVIZI_14A_IT.md#beta-1)
distingue le simulazioni dalle letture autenticate.

## Fase 14H

### Trovare e distinguere gli omonimi

1. Apri **Risolvi → Gestisci un dispositivo Alexa → Aggiorna elenco**.
   Puoi scorrere 50 voci per volta o cercare in tutte le pagine insieme.
   La ricerca accetta nome, alias, produttore, stanza e ID dell’entità HA.
2. Seleziona **Solo nomi duplicati**. Il totale conta i dispositivi
   interessati. Un vecchio alias può spiegare perché due nomi visibili
   diversi compaiono fra i risultati. L’alias condiviso appare nella voce.
3. Confronta le entità e le stanze. Per distinguere due «Lampada da parete»
   puoi incollare l’ID completo di una delle due e rinominarla «Lampada
   parete nord». Una voce disabilitata richiede prima una correzione
   nell’app Alexa. La posizione in elenco non identifica il dispositivo.
4. Verifica l’identità nel riepilogo, controlla l’anteprima e conferma
   solo la modifica scelta. Dopo la rilettura cerca entrambi i nomi.
   ASM non accorpa né elimina automaticamente dispositivi.

**Stanze e gruppi.** Filtra la destinazione quando aggiungi o sposti un
dispositivo. Quando lo rimuovi, cerca la stanza di partenza. In **Rinomina
un gruppo Alexa** il filtro appare sopra i 50 gruppi. La ricerca scarta la
selezione quando questa esce dai risultati. Un gruppo omonimo resta
bloccato anche se il filtro nasconde le altre corrispondenze.

**Controlli.** Se la lettura si interrompe o cambia revisione, le
modifiche restano disabilitate. Riparti da **Aggiorna elenco** o
**Aggiorna gruppi**. Il riepilogo dei report conserva il limite di
250 righe per elenco. I moduli e le verifiche di coda caricano
l’inventario completo. La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-14h)
distingue le prove sul catalogo sintetico da quelle su Alexa.

## Fase 14G

### Modificare un dispositivo dal pannello

Apri **Risolvi → Gestisci un dispositivo Alexa**. Usa **Aggiorna elenco**,
cerca per nome o stanza e scegli il dispositivo. Le operazioni disponibili
dipendono dalle sue assegnazioni. Una stanza già associata non può essere
scelta come nuova destinazione. In caso di nomi duplicati controlla anche
il produttore o l'entità. Una selezione ambigua blocca la preparazione.

Il pulsante di preparazione indica l'operazione e apre la proposta in coda.
Si può ancora annullare. Per uno spostamento servono entrambe le righe.
Una selezione incompleta o mista richiede di svuotare la coda e ricominciare.
Dopo **Verifica anteprima** scrivi `EXECUTE`, premi **Apri riepilogo finale**
e conferma. Il pannello aggiorna l'inventario e confronta l'identificativo e il
risultato atteso. In caso di dubbio usa **Torna ai dispositivi** e aggiorna
l'elenco prima di proporre altre modifiche.

**Verifica con Alexa.** In Chrome abbiamo caricato HTML e JavaScript
dell'installazione di prova e inoltrato le richieste alla sua API autenticata.
Con un dispositivo virtuale e due gruppi temporanei sono riusciti rinomina,
aggiunta, spostamento, rimozione e ripristino del nome. Verificati anche
annullamento, coda vuota e ricaricamento. Nessuna proposta scritta a mano.
La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-14g) elenca i riscontri.

**Verifica simulata.** A 1366 e 380 pixel abbiamo ripetuto l'intero ciclo,
compresi un nome occupato dopo l'anteprima e una risposta di aggiunta
senza la nuova appartenenza. In quest'ultimo caso la coda ha conservato
la stanza iniziale. Il test copre i due formati dello schermo in Chrome.

## Fase 14F

### Come controllare uno spostamento tra stanze

1. Verifica nell'inventario che il dispositivo appartenga alla stanza di
   partenza e che la destinazione sia quella desiderata.
2. Se il piano propone entrambe le operazioni, seleziona insieme l'aggiunta
   alla nuova stanza e la rimozione dalla precedente. Controlla che riguardino
   lo stesso dispositivo. Esegui **Anteprima coda** e rivedi le due righe.
3. Dopo la conferma la coda esegue prima l'aggiunta e aggiorna l'inventario.
   Se non trova il dispositivo nella destinazione, salta la rimozione.
   Il dispositivo potrebbe essere in entrambe le stanze. Aggiorna l'inventario
   prima di riprovare. Una rimozione selezionata da sola non ha questa protezione.
4. Verifica che il dispositivo compaia solo nella stanza prevista tra le due.
   Per annullare una modifica diretta prepara una nuova operazione inversa.

Nella [prova reale](MATRICE_SERVIZI_14A_IT.md#fase-14f) abbiamo selezionato
per prima la rimozione. Il JavaScript del pannello ha invertito l'ordine
e verificato l'aggiunta. Abbiamo controllato a parte il risultato finale.
La prova ha usato proposte manuali, i servizi installati e il catalogo Alexa.
Il [test automatico](../tests/integration/test_panel_endpoint_lifecycle.py)
simula anche la mancata conferma della destinazione.

## Fase 14E

### Come rinominare un gruppo

1. Apri **Risolvi → Rinomina un gruppo Alexa**. Il modulo si trova in
   **Stanze**. Se l'elenco manca o è datato, premi **Aggiorna gruppi**.
2. Scegli il gruppo, scrivi il nuovo nome e premi **Prepara la rinomina**.
   L'operazione controlla l'identità sul catalogo e prepara una proposta.
   Se ci sono azioni in coda, rivedile prima di proseguire.
3. Controlla il passaggio dal vecchio al nuovo nome e premi **Verifica anteprima**.
   La modifica riguarda il nome del gruppo su Alexa. I membri e le aree HA
   restano invariati. Puoi ancora annullare o svuotare la coda.
4. Con l'anteprima valida, scrivi `EXECUTE` e premi **Apri riepilogo finale**.
   Controlla ancora i due nomi e premi **Conferma rinomina**.
5. Attendi **Rinomina verificata su Alexa**. Il pannello confronta il nome
   e l'identificativo con un nuovo inventario. Se il risultato è incerto,
   aggiorna i gruppi e verifica prima di riprovare.

**ASM-026 corretto.** Il suggeritore può anche preparare una proposta per
un nome tecnico univoco. I duplicati richiedono una verifica manuale.
Il servizio 39 classifica le rinomine valide tra quelle da riesaminare.
L'applicazione automatica 40 le salta.

Su una seconda istanza HA abbiamo provato i pulsanti fino all'anteprima
con AMP autenticato. Per la conferma, l'annullamento e la rilettura
automatica abbiamo usato il pannello in Chrome con un catalogo sintetico.
La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-14e) separa i risultati.

## Fase 14D

**La rinomina di un gruppo dalla coda funziona con una proposta esplicita.**
Il servizio 38 ha creato un gruppo vuoto su Alexa. Il servizio 39 ha letto
una proposta preparata a mano in una cartella di prova e ha prodotto
il piano. La coda ha selezionato solo la rinomina del gruppo temporaneo.

La prova ha eseguito il JavaScript del pannello con Node.js, simulando
l'interfaccia di conferma. Le richieste sono passate dall'API del pannello
sulla seconda istanza HA. Il server ha verificato la revisione del piano,
l'anteprima e la conferma `EXECUTE`. La coda ha riletto i due report e
riconosciuto un'anteprima e una modifica riuscita. Una lettura separata
di Alexa ha confermato il nuovo nome e l'identificativo invariato.
Il servizio 44 ha poi eliminato il gruppo vuoto. La
[matrice](MATRICE_SERVIZI_14A_IT.md#fase-14d) riporta i controlli finali.

In questa versione il suggeritore segnalava il problema senza produrre
una rinomina da accodare. Il piano 39 indicava
`unsupported_or_not_implemented` anche per una rinomina eseguibile.
La [fase 14E](#fase-14e) corregge entrambi i problemi.

## Fase 14C · Coda, conferme e ripristini

L'API del pannello restituisce 400 se l'impronta indicata non corrisponde
al piano di esposizione, di regole o di riparazione. Anche la sincronizzazione
con un percorso di esclusione non supportato restituisce 400. Le risposte
indicano il campo da rivedere e omettono percorsi e impronte.

Con AMP autenticato, su quattro proposte di prova l'API HA ha prodotto
quattro permessi distinti e quattro report. Ciascun report indicava un
solo bersaglio in anteprima e corrispondeva alla revisione restituita.
Una revisione diversa ha prodotto 409. Dopo il test la cartella iniziale
è stata verificata nell'API e nella configurazione salvata.

Per verificare le quattro modifiche in coda, un processo separato ha caricato
i servizi installati con un catalogo Alexa simulato e la rete bloccata. Le
due rinomine, l'aggiunta e la rimozione hanno modificato il catalogo previsto.
Il pannello ha respinto una conferma incompleta (400), un piano modificato
e una destinazione cambiata (409). Sei riutilizzi del permesso di anteprima
sono stati respinti. Sono stati riletti 14 report, comprese le prove separate
di riparazione e ripristino.

Per annullare un'assegnazione HA, seleziona il report dell'esecuzione riuscita
e controlla l'anteprima. Il pannello consente solo la simulazione del ripristino.
L'esecuzione richiede il servizio HA 41. I tre file YAML si recuperano a mano
dalla copia indicata nel rispettivo report. La [matrice](MATRICE_SERVIZI_14A_IT.md#fase-14c)
separa le modifiche locali dalle prove con il catalogo simulato.

## Fase 14B · Ripetizione dopo le sei correzioni

La [matrice aggiornata](MATRICE_SERVIZI_14A_IT.md#rilievi) riporta i casi
precedenti e gli esiti ottenuti con la nuova installazione. Le 60 chiamate
singole sono state ripetute con i controlli di autorizzazione e di schema.

Nel pannello, una selezione vuota per l'approvazione YAML o delle regole
si ferma prima del servizio (409). Una scelta estranea alla fonte o un audit
passato alla pulizia al posto del piano produce un errore di validazione
(400). Le cinque richieste all'API del pannello hanno lasciato invariati i
report. Le prove locali eseguono il JavaScript della coda su dati sintetici
e controllano anche le richieste generate per otto sorgenti YAML.

Per ripetere una prova dopo l'aggiornamento, ricrea il piano sorgente,
seleziona le proposte nello stesso report e controlla la nuova anteprima.
Le approvazioni precedenti restano archiviate. Per provare l'esecuzione
sul cloud serve ancora un account dedicato.

## Fase 14A · Servizi diretti di Home Assistant

La [matrice dei 60 servizi](MATRICE_SERVIZI_14A_IT.md) distingue report,
anteprime, operazioni saltate e blocchi. Per ogni servizio è stata eseguita
una chiamata da amministratore, una da utente standard e una con un campo
estraneo. Tutte le chiamate dell'utente standard sono state respinte.
Le prove hanno usato le API dei servizi. La verifica dei pulsanti e delle
conferme del pannello resta descritta nelle sezioni precedenti.

**Nella versione esaminata in 14A**, una lista vuota poteva includere tutte
le regole proposte e un'azione estranea al piano YAML poteva arrivare
fino all'anteprima. Le due prove si sono fermate prima di
applicare modifiche. Il [registro dei sei rilievi](MATRICE_SERVIZI_14A_IT.md#rilievi)
include anche i falsi avvisi dopo la ricerca, i prerequisiti Matter, i campi
obbligatori dei moduli e la verifica della fonte del piano di pulizia.

## Fasi 11–13B · Collaudo su Home Assistant

La prova ha usato HAOS 18.4, Core 2026.12.2 e Alexa Media Player 5.24.1.
Senza AMP il flusso si ferma prima della registrazione. Con AMP installato
senza account si configura ASM e si ottiene un errore di sessione nel report.
Con AMP autenticato sono riusciti la lettura del catalogo, il confronto e
l'analisi. Nessuna scrittura cloud o prova di comando fisico.

| Caso | Verifica dopo la correzione |
|---|---|
| ASM-012 · Privacy | L'utente standard vede sulle 19 entità solo gli attributi HA per nome, icona e classe. Le API dati e azioni restituiscono 401. I percorsi restano nel riepilogo amministrativo. |
| ASM-013 · Disattivazione e rimozione | Senza YAML esplicito, zero servizi e zero entità, nessuna voce nel menu, pagina HTML e tre API a 404 per l'amministratore. Alla riattivazione o alla nuova aggiunta ritornano 60 servizi e 19 entità con gli stessi ID. I report rimangono invariati. |
| ASM-014 · Disponibilità | In una cartella vuota le entità sono indisponibili. Il controllo reale della sessione mostra `ok` senza piano. Un report di prova separato produce `error`, un conteggio zero e un avviso attivo. |
| ASM-015 · Opzioni | Il cambio di cartella e il ripristino agiscono subito. La nuova anteprima è necessaria dopo il cambio del client. |

L'utente standard riceve 401 anche via servizi diretti. Le quattro operazioni
di coda senza anteprima ricevono 409 per l'amministratore e 401 per l'utente
standard. Nessuna richiesta respinta produce nuovi report. La pagina HTML
statica dell'integrazione attiva è necessaria al caricamento dell'iframe.
Il comportamento con configurazione YAML esplicita e gli errori di scaricamento
delle piattaforme sono coperti dai test locali.

## Prove precedenti

### Fasi 4–6

- **Coda e permessi.** La selezione viene ricostruita dal piano. L'anteprima
  dura cinque minuti e vale una sola volta per utente, account, destinatario
  e versione del piano. Le prove coprono revoca, sostituzione del destinatario,
  doppio invio, scadenza, piano vuoto e azioni non univoche. Il gestore
  rifiuta i servizi richiesti da utenti privi di privilegi amministrativi.
- **Esiti.** Il pannello confronta il nome e l'impronta del report scritto
  dalla richiesta. La sola accettazione HTTP lascia l'esito incerto.
  Un'aggiunta alla stanza deve risultare nell'inventario prima della
  rimozione dipendente. La ricerca senza ID apre il modulo dedicato.
- **Prerequisiti.** Nel primo avvio simulato senza YAML si osservano 21 passi
  riusciti, un confronto saltato e 13 facoltativi assenti su 35. Con YAML
  minimo e secondo inventario si osservano 32 riusciti e tre controlli
  del bridge bloccati. Gli errori sono zero in entrambi i casi. `completed`
  indica i gestori terminati, `ok` i controlli riusciti. I conteggi precedenti
  sono disponibili in `legacy_counts`.

### Fasi 7–10

- **Navigazione.** In Chromium con dati sintetici abbiamo seguito una proposta
  fino alla coda, controllato la selezione conservata e confermato una singola
  azione simulata. La ricerca senza ID della skill apre il modulo senza invii.
  I dati eseguibili della vecchia coda vengono scartati.
- **Dashboard.** Le nove viste sono state provate a 1366 × 780 e 380 × 780,
  rispettivamente in tema chiaro e scuro, senza scorrimento orizzontale né
  eccezioni JavaScript. Sul telefono rimangono fisse le tre schede principali.
  La [matrice](MATRICE_COMANDI_IT.md) distingue azioni e schede informative.
- **Luci composte.** Il wizard blocca identificativi mancanti o coincidenti.
  Le prove coprono la scelta della modalità Matter, le tre anteprime YAML
  e la rimozione dei risultati precedenti dopo un blocco. Nessun dispositivo
  fisico è stato comandato.
- **Manuali.** Verificati i PDF del manuale e del riferimento, rispettivamente
  di 22 e 28 pagine. Controllati anche collegamenti, metadati e impronte.
- **Regressioni.** Su 826 casi dell'integrazione e 61 del repository, 879
  sono riusciti e 8 sono stati saltati. Sette dipendono da materiale locale
  escluso dalla distribuzione e uno dai permessi del sistema operativo.
  Compilazione Python e controllo della sintassi JavaScript riusciti.

## Rilievo iniziale prima delle correzioni

Le sezioni successive conservano il comportamento iniziale e i criteri con
cui riprodurre i difetti. Per lo stato attuale valgono i risultati sopra e
i [limiti del candidato](AI_HANDOFF.md).

### Cosa è stato provato

- Il pannello originale è stato caricato in Chromium con un profilo temporaneo,
  richieste intercettate localmente e dati sintetici. Nessuna connessione a un
  account o a un impianto. Provate le tre modalità, le nove viste a 1366 e 380
  pixel, la ricerca per servizio, 14 filtri, le schede e i pulsanti con
  attributo `data-service`. Le prove programmatiche controllano gli eventi
  anche per elementi nei menu chiusi. Non attestano la raggiungibilità di ogni
  riga dinamica con mouse, tastiera o lettore di schermo.
- Il catalogo rappresenta 59 servizi con 61 schede. Due varianti di esportazione
  e due varianti del piano stanze spiegano la differenza. 54 schede hanno
  pulsanti e 7 rinviano ad altri percorsi. A queste si aggiungono 60 pulsanti
  dichiarativi e il modulo Discovery, provato vuoto e compilato.
- Le 115 richieste generate riguardano 52 servizi distinti. Tutte conservano
  il servizio richiesto, superano la pulizia dei campi e lo schema registrato
  e partono senza esecuzione. Otto prove supplementari coprono i percorsi
  indiretti e i due rifiuti previsti. La matrice distingue i due gruppi.
- I gestori Python effettivi sono stati eseguiti in sequenza con registri HA
  simulati, inventario sintetico, sessione simulata, servizi HA locali e file
  temporanei. I servizi che consumano altri report possono quindi leggere
  quelli prodotti dai passaggi precedenti. Nessuna scrittura sul cloud o su HA.
  Il clic di conferma della coda ha raggiunto solo un intercettore JavaScript.
- Senza `alexa.yaml` e `scripts.yaml`, 34 delle 115 richieste generano eccezioni
  di prerequisito su 17 servizi distinti. Ripetendo il percorso con il solo
  `alexa.yaml` minimo e poi con entrambi i file, nessuna delle 115 genera
  eccezioni. Un report bloccato può comunque accompagnare una risposta HTTP 200.
- Non sono stati verificati il login reale, una nuova installazione, il
  microfono di Echo, le modifiche fisiche o l'adozione effettiva da Amazon.

### Correzioni proposte nella prima revisione

| Priorità | Percorso e prova | Correzione proposta e criterio di accettazione |
|---|---|---|
| P0 | **Coda persistente**. Con una vecchia rinomina, zero righe nel piano attuale e conferma esplicita, il browser invia una richiesta simulata. Lo stesso ID ora revocato resta nel conteggio delle azioni eseguibili. Con ID diverso la proposta è esclusa correttamente. | Salvare soltanto la selezione. Ricostruire permessi, dati e destinatario da un piano attuale univoco. Vincolare l'anteprima all'impronta della proposta, all'account e alla scadenza. Rifiutare anche sul server una richiesta obsoleta. Zero invii se manca la proposta, è cambiata, scaduta o revocata. |
| P0 | **Anteprima bloccata indicata come valida**. La scheda Discovery e il menu inviano dati vuoti. Il gestore risponde `BLOCKED` con `missing_skill_id`. Il pannello mostra «Anteprima generata» e restituisce `operation_ok=true`. Il modulo dedicato invece rifiuta l'input vuoto e con un ID genera una simulazione. | Fare aprire a entrambi i pulsanti lo stesso modulo. Preservare il motivo del blocco nella risposta. Distinguere espressamente gli stati bloccato, saltato, parziale, fallito e simulato. Una simulazione valida può avere `ok=false` perché la modifica non è stata eseguita. Verificare lo stato specifico del servizio. |
| P0 | **Avvio senza YAML**. «Aggiorna analisi» esegue un flusso di 35 passi. Senza YAML, 20 risultano completati, 3 falliscono direttamente e 12 sono saltati per dipendenza. Il conteggio di 15 errori incorpora i 12 saltati. Anche i riepiloghi vengono esclusi. Con YAML minimo il flusso restituisce 35/35, pur con report nativi bloccati per assenza di dati. | Individuare le capacità disponibili prima di pianificare il flusso. Garantire inventario, stanze e riepilogo anche senza skill. Separare mancante facoltativo, errore, saltato e bloccato. Distinguere servizi terminati e controlli funzionali riusciti. Mantenere i conteggi legacy per compatibilità e impedire il riuso silenzioso di report vecchi. |
| P0 | **Autorizzazioni**. Il pannello richiede un amministratore. La registrazione ordinaria dei servizi HA non dimostra lo stesso vincolo per chiamate dirette. La selezione AMP con più corrispondenze e filtro esplicito può scegliere la prima. Osservazioni sul codice, senza prova di accesso non autorizzato. | Verificare separatamente amministratore, utente standard e contesti interni autorizzati. Richiedere l'identificazione univoca dell'account. Aggiungere prove sui servizi che scrivono e preservare i controlli del controller interno. |

### Incoerenze iniziali nei percorsi

| Priorità | Osservazione | Correzione proposta |
|---|---|---|
| P1 | **Esito della coda**. Con una risposta positiva priva di riscontro, la rinomina simulata resta `ok=true` e `observed=false`. Il testo finale invita correttamente a verificare, ma il conteggio considera solo gli errori. | Per ogni azione correlare il report appena prodotto e verificare lo stato atteso. Separare inviata, confermata, incerta, bloccata e fallita. Non ritentare automaticamente. Conservare la verifica esistente prima di una rimozione dipendente. |
| P1 | **Vai alla coda** apre il menu esperto nella vista strumenti. Il pulsante di esecuzione resta nascosto. Il percorso guidato azzera la selezione prima di aggiungere una riga e lo scorrimento lascia chiusi due pannelli. | Aprire Risolvi, Piani operativi e i controlli di modifica in ordine, con focus sulla revisione. Mantenere la coda precedente o chiedere se sostituirla. Nessuna esecuzione al cambio vista. |
| P1 | **Guida e conferma**. Due scorciatoie «Genera anteprima» chiamano sempre `apply_policy`. La guida chiede di incollare un hash ma il campo accetta solo `EXECUTE`. L'esecuzione dal pannello riguarda due rinomine e due modifiche di appartenenza. | Rendere contestuali i pulsanti. Per YAML e regole indicare chiaramente dove termina l'anteprima e come usare il servizio HA documentato. Non ampliare i permessi per far coincidere la guida. |
| P1 | **Rimuovi dispositivo / stanza**. La stessa nota promette entrambe le operazioni in Risolvi. L'API pannello respinge la rimozione endpoint e accetta solo l'anteprima per il gruppo. Il controller interno è correttamente escluso. | Distinguere «Solo servizio HA», «Anteprima» e «Applicabile dopo revisione». Conservare i rifiuti. Mostrare sempre destinatario, effetto e recuperabilità. |
| P1 | **Dettagli e proposte**. La navigazione del gestore regole apre YAML e il consulente nomi apre Stanze. Entrambi i filtri escludono le proprie righe. Le verifiche di controllo per YAML e assegnazione stanze trovano invece la riga. I collegamenti alle proposte non trasmettono i singoli ID. | Passare ID della segnalazione, proposte e riferimento del report, aprire la sezione giusta e selezionare la riga. Se resta soltanto l'ultimo report, avvisare prima del cambio di fonte. |
| P1 | **Identità in Panoramica**. Due gruppi distinti con lo stesso nome e ID mascherati diversi sono mostrati come un solo oggetto. Identificativi grezzi e mascherati possono separare una proposta dalla causa. | Usare la chiave stabile della sorgente, includere il tipo di oggetto e l'ID del gruppo. Tenere separati i casi ambigui e disabilitare le applicazioni incerte. |
| P1 | **Luce composta**. «Crea la funzione principale» invia dati vuoti, genera una riga bloccata e zero frammenti. Il pannello non inoltra `verified_matter`. Il piano delle regole approvate senza selezione produce zero righe. | Richiedere master, relè e luce prima della generazione. Mostrare le capacità, il tipo di template e i prerequisiti. Collegare l'approvazione alle righe selezionate e bloccare i piani vuoti. |
| P1 | **Campi dei servizi**. Il modulo `build_native_dispatch_dry_run` offre `state_report_path` e il gestore lo legge, ma lo schema lo rifiuta. Altre 14 definizioni omettono un'opzione accettata dallo schema. | Testare l'opzione con percorso confinato e tipo di report corretto. Per le omissioni verificare separatamente alias e campi tecnici prima di decidere quali esporre. |
| P2 | **Storico, esportazione e ripristino**. CSV e Markdown sono distinti correttamente, ma il pannello non include `export_report` tra i report e l'esito resta sconosciuto. Il confronto selezionato controlla solo la risposta. Il ripristino predefinito simula l'ultimo report di riparazione. | Mostrare nome dell'artefatto ed esito del confronto correlato. Richiedere il report da ripristinare e mostrare le sole operazioni recuperabili. Evitare di presentarlo come annullamento della coda. |
| P2 | **Testi e spazio disponibile**. La descrizione del controllo voce promette una risposta effettiva. Restano pulsanti tecnici in inglese. A 380 × 780 l'intestazione avanzata occupa 263 px e sale a 637 con il menu esperto aperto nel percorso provato. | Usare «Analizza nomi e stanze» con indicazione di simulazione. Offrire un'unica raccolta di comandi ricercabile, con i dettagli tecnici su richiesta. Su telefono rendere fissa solo la navigazione essenziale. |

### Controlli da conservare

La ricerca ritrova ogni nome tecnico e i 14 filtri restituiscono le schede
attese. Il cambio di modalità porta alla vista prevista. Le prove con coda
vuota, conferma incompleta, annullamento nel dialogo e confronto senza
selezione non inviano richieste. Nessuna delle nove viste nel campione
vuoto ha prodotto errori JavaScript o eccedenze orizzontali della pagina.

## Riferimenti per le regressioni

Il codice del pannello è incorporato in stringhe Python. Cercare i simboli
nel [JavaScript](../custom_components/alexa_surface_manager/panel_js.py)
e nel [modello HTML](../custom_components/alexa_surface_manager/panel_template.py).

- Coda ed esiti — `loadQueueState`, `reconcileQueueWithPlanRows`,
  `queueExecuteSummary`, `runQueuedActions`, `runAction`, `reportHasFailure`.
- Navigazione — `renderGuidedWorklist`, `canonicalGuidedItems`,
  `canonicalSourceTarget`, `planRowsForCurrentView` e `openReportDetail`.
- Permessi e report — [panel.py](../custom_components/alexa_surface_manager/panel.py),
  [schemi](../custom_components/alexa_surface_manager/service_schemas.py),
  [metadati](../custom_components/alexa_surface_manager/services.yaml).
- Prerequisiti e conteggi — [flusso voce](../custom_components/alexa_surface_manager/service_handlers_voice.py).
