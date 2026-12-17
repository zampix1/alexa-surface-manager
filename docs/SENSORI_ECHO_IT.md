# Sensori Echo · Esito delle prove 23A–23C

**17 dicembre 2026 · Ricerca sospesa.** I sensori Echo restano fuori
dalla beta.3. Per decidere quando spegnere una luce, usa in Home Assistant
un sensore locale che segnali tempestivamente le variazioni.
In particolare, `NOT_DETECTED` con rilevamento disabilitato non permette
di concludere che la stanza sia vuota.

## 23A · Cosa espone il catalogo

Abbiamo eseguito tre controlli su un gruppo di quattro Echo Dot di quinta
generazione, con e senza orologio. Tutti risultavano online. Le query GraphQL con i campi
specifici dei singoli tipi hanno restituito temperatura, illuminamento e
proprietà del rilevamento a ultrasuoni. Una query limitata ai nomi delle
funzioni aveva dato un inventario incompleto.

Su tutti e quattro il rilevamento risultava `DISABLED` e lo stato
`NOT_DETECTED`. La presenza di una funzione nel catalogo non garantisce
che sia attiva, che invii eventi o che accetti comandi.

## 23B · Quanto sono recenti le misure

Su un solo Echo abbiamo confrontato l'ora di ogni richiesta con
`timeOfSample`, l'ora del campione restituito da Amazon. Per riconoscere
una nuova misura conta anche questo campo. Un valore identico può infatti
provenire da due campioni diversi.

| Prova | Risultato |
|---|---|
| 46 letture in circa 26 minuti | Per ciascuna delle quattro proprietà, valore e timestamp sono rimasti invariati anche cambiando la tolleranza alla latenza o chiedendo età massima zero. |
| Accensione della luce per circa 57 secondi e ripristino | L'assorbimento è passato da zero a circa 40 W e poi a zero. Nove letture, quattro a luce accesa, hanno restituito lo stesso campione di illuminamento. Mancava un luxmetro indipendente nella stanza. |
| Attivazione del movimento | Un solo tentativo con `setEndpointFeatures` e `motionSensor.setEnablement`. HTTP 200, nessun successo per il dispositivo, errore interno `NOT_FOUND` (`Capability not found`). Alla rilettura risultava ancora disabilitato. |

Non abbiamo osservato una nuova misura durante il cambio di luce.
Resta quindi sconosciuto il tempo che intercorre tra una variazione fisica
e il suo eventuale arrivo nel cloud.

### Temperatura su sette giorni

- Nello storico aggregato di Amazon, 99 delle 2.017 posizioni erano
  attribuibili al solo Echo in prova. Gli intervalli fra quei punti andavano
  da 5 minuti a 10 ore e 20 minuti, con mediana di 57 minuti e 30 secondi.
- In Home Assistant, Alexa Media Player ha registrato 86 variazioni
  numeriche. Dei 79 intervalli senza interruzioni, 69 erano prossimi a
  multipli di 20 minuti. Il registro delle variazioni omette le letture
  che restituiscono lo stesso valore.
- Su una griglia di 5 minuti, in 2.007 confronti validi fra gli ultimi
  valori disponibili, la temperatura tramite Alexa Media Player era in media
  superiore di 0,14 °C e 0,75 °C rispetto a due riferimenti locali.
  Posizione e orario dei campioni possono influire sul confronto.

Nessuna di queste serie stabilisce ogni quanto l'Echo misuri la temperatura
o Amazon pubblichi un nuovo campione. Interrogare il cloud più spesso
non ha prodotto dati più recenti nelle prove eseguite.

## 23C · Verifiche preliminari, prova della routine sospesa

Il catalogo delle routine ha indicato due possibili attivatori per l'Echo
in prova, `occupancyDetectionStateTrigger` e `temperatureSensorTrigger`.
Nell'elenco restituito non risultavano routine con quel dispositivo come
attivatore. **Nessuna routine è stata creata o modificata.** L'effetto
dell'attivazione di una routine sulla frequenza di aggiornamento resta
sconosciuto.

In entrambe le riletture di questa fase, temperatura, illuminamento,
abilitazione e movimento conservavano i timestamp della fase 23B.
All'ultima lettura i campioni avevano oltre due ore,
mentre lo stato di raggiungibilità era stato campionato meno di cinque
minuti prima. Sono verifiche puntuali, con una pausa fra le due fasi.
L'età osservata non stabilisce un intervallo fisso di aggiornamento.

L'utilizzatore ha riferito luci accese e movimento nell'ambiente senza
aggiornamenti visibili. L'osservazione è separata dalla prova controllata
e non è sincronizzata con le interrogazioni. Non consente di diagnosticare
un guasto del sensore.

## Decisione per la beta.3

Nessuna interrogazione periodica aggiunta, nessun nuovo servizio e nessuna
dipendenza da routine di presenza. Per riaprire la prova servirà confrontare
finestre equivalenti con e senza routine, verificare l'effettiva abilitazione
del movimento e registrare i nuovi timestamp insieme a un riferimento locale.
Questa ricerca è indipendente dal [collaudo dei 60 servizi](MATRICE_SERVIZI_14A_IT.md).
