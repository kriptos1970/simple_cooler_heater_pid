![Logo](assets/logo.png)
# Simple Cooler Heater PID Controller

**Fork mirato di [Simple PID Controller](https://github.com/bvweerd/simple_pid_controller) che aggiunge la modalità raffreddamento e il controllo diretto di un'entità di uscita.**

> Questo README descrive solo le differenze di questo fork e come installarlo.
> Il progetto upstream resta il riferimento per taratura PID, terminologia,
> entità standard e comportamento generale:
> [bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller#readme).

> **Vibe coding (modifiche del fork).** Il supporto alla modalità raffreddamento,
> l'entità di uscita, la traduzione italiana, la documentazione e l'automazione
> del repository aggiunti in questo fork sono stati sviluppati con un flusso
> conversazionale assistito dall'AI. L'integrazione upstream è precedente a
> questo lavoro.

[English](README.md)

## Cosa aggiunge questo fork

### Modalità raffreddamento

Ogni controller riceve un interruttore **Cooling Mode** (`cooling_mode`), attivo
di default per le nuove installazioni.

- **Cooling Mode attivo:** i tre guadagni PID vengono invertiti di segno prima
  del calcolo, quindi l'uscita aumenta quando la temperatura misurata sale. È il
  comportamento necessario per una ventola, una cella di Peltier o un altro
  attuatore di raffreddamento.
- **Cooling Mode disattivo:** viene usato il comportamento originale di
  riscaldamento.
- Le configurazioni esistenti continuano a funzionare; lo stato
  dell'interruttore viene ripristinato dopo un riavvio.

### Entità di uscita opzionale

Il config flow e le opzioni accettano ora un campo opzionale **Output Entity**.

Quando è impostato, ogni aggiornamento del PID scrive direttamente l'uscita
calcolata sull'entità selezionata:

| Dominio del target | Servizio usato | Note |
|---|---|---|
| `number`, `input_number` | `set_value` | Arrotondato quando lo step del target è 1 o superiore |
| `fan` | `set_percentage` | Limitato a 0–100 |
| `light` | `turn_on` con `brightness_pct` | Limitato a 0–100 |

Lasciare il campo vuoto per mantenere il comportamento upstream: l'integrazione
pubblica solo il sensore `PID Output` e un'automazione esterna decide cosa fare.
I domini non supportati vengono ignorati e registrati come warning.

### Interfaccia italiana

`translations/it.json` aggiunge etichette italiane per il config flow e diverse
entità.

## Requisiti

- Home Assistant con supporto per integrazioni personalizzate.
- Un `sensor` numerico come variabile di processo.
- `simple-pid==2.0.1`, installato automaticamente da Home Assistant.
- Un solo controller PID dovrebbe pilotare una determinata entità di uscita.

## Installazione

### HACS (consigliato)

1. Aprire **HACS → Integrazioni**.
2. Aprire il menu **⋮** → **Repository personalizzati**.
3. Aggiungere `https://github.com/kriptos1970/simple_cooler_heater_pid` e
   scegliere **Integration**.
4. Cercare **Simple cooler heater PID Controller**, installarlo e riavviare Home
   Assistant.

### Manuale

1. Copiare `custom_components/simple_cooler_heater_pid` in
   `/config/custom_components/`.
2. Riavviare Home Assistant.

### Configurazione

1. Andare in **Impostazioni → Dispositivi e servizi → Aggiungi integrazione** e
   scegliere **Simple cooler heater PID Controller**.
2. Inserire un nome, il sensore di ingresso, gli intervalli di ingresso/uscita
   e, se serve, l'**Output Entity**.
3. Aprire il controller, impostare i parametri PID e usare l'interruttore
   **Cooling Mode** per scegliere raffreddamento o riscaldamento.

### Rimozione

Eliminare l'integrazione da **Impostazioni → Dispositivi e servizi**. Per
un'installazione manuale, cancellare la cartella
`custom_components/simple_cooler_heater_pid` e riavviare Home Assistant.

## Supporto

Usare l'[issue tracker](https://github.com/kriptos1970/simple_cooler_heater_pid/issues)
per questo fork. Per il comportamento PID standard e la sua documentazione, fare
riferimento al progetto upstream.

## Origine e crediti

Questo fork si basa su
[bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller)
(Apache-2.0) e usa [simple-pid](https://pypi.org/project/simple-pid/). Il lavoro
specifico del fork è stato sviluppato con iterazione conversazionale assistita
dall'AI: il maintainer ha definito i requisiti e revisionato il risultato;
l'assistente AI ha prodotto le modifiche al codice, i test e la documentazione.
Il progetto upstream è precedente a questo lavoro.

## Licenza

[Apache License 2.0](LICENSE). Questo repository è un fork di un progetto
Apache-2.0 e mantiene quella licenza; la licenza MIT usata dagli altri progetti
di questo account non si applica qui. Vedi [NOTICE](NOTICE) per l'attribuzione
upstream e il riepilogo delle modifiche.
