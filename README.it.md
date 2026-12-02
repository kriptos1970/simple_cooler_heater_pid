![Logo](assets/logo.png)
# Simple Cooler Heater PID Controller

> Questo **fork** dell'originale [simple_pid_controller](https://github.com/bvweerd/simple_pid_controller) ne estende le funzionalità aggiungendo la **Modalità raffreddamento** e la possibilità di selezionare un'**entità di output** personalizzata.  
>  
> Simple PID Controller è un'integrazione Home Assistant che offre controllo PID in tempo reale con un'interfaccia intuitiva per taratura e diagnostica.

> **Vibe coding (modifiche del fork).** Le funzionalità della modalità
> raffreddamento, l'entità di output personalizzata, la documentazione e
> l'automazione del repository aggiunte in questo fork sono state sviluppate con
> un flusso conversazionale assistito dall'AI (vibe coding). L'integrazione
> upstream è precedente a questo lavoro. Vedi
> [Origine e crediti](#origine-e-crediti).

[English](README.md)

---

### Modalità raffreddamento

- In **Modalità raffreddamento** l'uscita del PID viene **invertita**, così il
  controller può regolare sistemi in cui è necessario **diminuire** la variabile
  di controllo (per esempio accendere una ventola per abbassare la temperatura),
  invece di aumentarla come nella modalità riscaldamento.

- ✅ La nuova funzione è pienamente compatibile con la configurazione esistente.

- Introduce un **interruttore nella UI** (`cooling_mode`) per passare
  dinamicamente tra riscaldamento e raffreddamento.

---

### Casi d'uso

Questa estensione è particolarmente utile per:
- raffreddamento attivo di armadi e box chiusi
- controllo di ventole in base alla temperatura
- altri sistemi con risposta inversa


---

## 📚 Indice
- [Funzionalità](#funzionalità)
- [Installazione](#installazione)
  - [HACS (consigliato)](#hacs-consigliato)
  - [Installazione manuale](#installazione-manuale)
  - [Rimozione](#rimozione)
- [Configurazione](#configurazione)
- [Panoramica entità](#panoramica-entità)
- [Guida alla taratura PID](#guida-alla-taratura-pid)
  - [Taratura manuale](#1-manuale-prova-ed-errore)
  - [Metodo Ziegler–Nichols](#2-metodo-zieglernichols)
- [Come funziona in pratica](#come-funziona-in-pratica)
- [Documentazione estesa](#documentazione-estesa)
- [Origine e crediti](#origine-e-crediti)
- [Supporto e sviluppo](#supporto-e-sviluppo)
- [Licenza](#licenza)
- [Azioni di servizio](#azioni-di-servizio)


---

## ✨ Funzionalità

- **Taratura PID live** tramite entità Number.
- **Diagnostica** dei termini P, I e D (opzionale).
- **Interruttori** per modalità automatica e proporzionale sulla misura.
- **Limiti di uscita**, setpoint e sample time configurabili.

### Entità incluse

| Piattaforma | Entità                    | Scopo                                   |
|-------------|---------------------------|-----------------------------------------|
| Sensor      | `PID Output`              | Uscita attuale del controller in percentuale |
| Sensor      | `PID P Contribution`      | Valore del termine proporzionale (diagnostica) |
| Sensor      | `PID I Contribution`      | Valore del termine integrale (diagnostica) |
| Sensor      | `PID D Contribution`      | Valore del termine derivativo (diagnostica) |
| Number      | `Kp`, `Ki`, `Kd`          | Guadagni PID                            |
| Number      | `Setpoint`                | Valore target desiderato                |
| Number      | `Output Min` / `Max`      | Limiti minimo e massimo dell'uscita     |
| Number      | `Sample Time`             | Intervallo di valutazione del PID        |
| Switch      | `Auto Mode`               | Attiva/disattiva il controllo automatico |
| Switch      | `Proportional on Measurement` | Usa la misura invece dell'errore per il termine P |
| Switch      | `Windup Protection`       | Attiva/disattiva la protezione dall'integrale windup |
| Switch      | `Cooler mode`             | Attiva/disattiva la modalità raffreddamento |


> 💡 Tutte le entità sono modificabili dalla UI in **Impostazioni > Dispositivi e servizi > [Il tuo controller] > Opzioni**.

---

## 🔧 Installazione

### HACS (consigliato)

1. Nella UI di Home Assistant andare in **HACS > Integrazioni**
2. Aprire il menu con i tre puntini (⋮) e scegliere **Repository personalizzati**
3. Aggiungere:
   ```text
   https://github.com/kriptos1970/simple_cooler_heater_pid
   ```
   Selezionare **Integration** come tipo
4. Cercare **Simple PID Controller** e installarlo
5. Riavviare Home Assistant

### Installazione manuale

1. Scaricare o clonare questo repository
2. Copiare `simple_cooler_heater_pid` in `/config/custom_components/`
3. Riavviare Home Assistant

### Rimozione
Per rimuovere Simple PID Controller andare in **Impostazioni > Dispositivi e servizi**, selezionare **Simple PID Controller** e cliccare **Elimina**. Se l'installazione era manuale, cancellare la cartella `custom_components/simple_cooler_heater_pid` e riavviare Home Assistant.

---

## ⚙️ Configurazione
Il controller si configura dalla UI tramite il Config Flow {% term config_flow %}.

1. Andare in **Impostazioni > Dispositivi e servizi**
2. Cliccare **Aggiungi integrazione** e scegliere **Simple PID Controller**
3. Inserire:
   - **Nome**: per esempio "Heater Controller"
   - **Entità sensore**: per esempio `sensor.living_room_temperature`
4. Confermare e completare la configurazione

**Intervallo predefinito:**  
L'intervallo del setpoint è impostato di default a **0,0 – 100,0**. Per
personalizzarlo, selezionare l'integrazione in **Impostazioni > Dispositivi e
servizi**, cliccare **Opzioni**, modificare **Range Min** e **Range Max** e
salvare.

---

## 📊 Panoramica entità

| Piattaforma | Suffisso entità               | Descrizione                                        |
|-------------|-------------------------------|----------------------------------------------------|
| Sensor      | `PID Output`                  | Uscita attuale del controller (%).                 |
| Sensor      | `PID P/I/D Contribution`      | Termini diagnostici. Disattivati di default.       |
| Number      | `Kp`, `Ki`, `Kd`              | Guadagni PID.                                      |
| Number      | `Setpoint`                    | Target desiderato del sistema.                     |
| Number      | `Output Min` / `Output Max`   | Limiti minimo e massimo del controllo.             |
| Number      | `Sample Time`                 | Intervallo di valutazione del PID in secondi.      |
| Switch      | `Auto Mode`                   | Attiva/disattiva l'automazione PID.                |
| Switch      | `Proportional on Measurement` | Usa la misura invece dell'errore per il termine P. |
| Switch      | `Windup Protection`           | Attiva/disattiva la protezione dal windup.         |
| Switch      | `Cooler mode`                 | Attiva/disattiva la modalità raffreddamento.       |

---

## 🎯 Guida alla taratura PID

Un controller PID corregge continuamente la differenza tra **setpoint** e
**valore misurato** usando:

- **P (Proporzionale)**: reagisce all'errore presente
- **I (Integrale)**: compensa l'errore passato
- **D (Derivativo)**: prevede l'andamento futuro dell'errore

<a id="1-manuale-prova-ed-errore"></a>
<details>
<summary><strong>1. Manuale (prova ed errore)</strong></summary>

1. Impostare `Ki` e `Kd` a 0
2. Partire con un `Kp` piccolo (per esempio 1.0)
3. Aumentare `Kp` finché compaiono oscillazioni
4. Dimezzare quel valore di `Kp`
5. Aumentare `Ki` per ridurre l'errore a regime
6. Aggiungere `Kd` per smorzare le oscillazioni

</details>

<a id="2-metodo-zieglernichols"></a>
<details>
<summary><strong>2. Metodo Ziegler–Nichols</strong></summary>

1. Impostare `Ki = 0`, `Kd = 0` e aumentare `Kp` fino a oscillazioni sostenute
2. Misurare:
   - **Ku** = guadagno critico
   - **Pu** = periodo di oscillazione
3. Applicare:
   - `Kp = 0.6 × Ku`
   - `Ki = 1.2 × Ku / Pu`
   - `Kd = 0.075 × Ku × Pu`

</details>

---

### Come funziona in pratica

1. **Inizializzazione**  
   - All'avvio (o al cambio delle opzioni) viene impostato un unico valore di
     `sample_time` in secondi.  
   - Viene registrato un callback periodico con lo scheduler di Home Assistant
     (`async_track_time_interval` o `DataUpdateCoordinator`) usando lo stesso
     `sample_time`.  

2. **Tick del coordinator**  
   - Ogni `sample_time` secondi lo scheduler di Home Assistant richiama il
     metodo di aggiornamento.  
   - Viene letta subito la variabile di processo corrente (per esempio il
     sensore di temperatura) e passata alla logica PID.

3. **Logica PID e uscita**  
   - L'algoritmo PID calcola i termini proporzionale, integrale e derivativo e
     scrive il risultato sull'entità di destinazione (per esempio un
     riscaldatore o un setpoint).

4. **Modifica del sample time**
   - Cambiare `sample_time` nelle opzioni dell'integrazione ha effetto alla fine
     dell'intervallo corrente: non serve riavviare Home Assistant.  
   - Al tick successivo il coordinator usa il nuovo intervallo.

---

## 📚 Documentazione estesa

L'integrazione si basa su simple-pid
[https://pypi.org/project/simple-pid/](https://pypi.org/project/simple-pid/)

La guida utente è qui:
[https://simple-pid.readthedocs.io/en/latest/user_guide.html#user-guide](https://simple-pid.readthedocs.io/en/latest/user_guide.html#user-guide)

---

## 🧬 Origine e crediti

Questo repository è un fork. I seguenti progetti hanno fornito il codice, le
librerie e la documentazione usati per realizzarlo:

| Progetto | Cosa è stato usato |
|---|---|
| [bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller) | Integrazione originale da cui deriva questo fork: codice, modello delle entità e documentazione, distribuiti con licenza Apache-2.0. |
| [simple-pid](https://pypi.org/project/simple-pid/) | Algoritmo PID usato dall'integrazione (`simple-pid==2.0.1`). |
| [Documentazione per sviluppatori di Home Assistant](https://developers.home-assistant.io/) | Config flow, coordinator, piattaforme delle entità, diagnostica e pattern di test. |
| [HACS](https://hacs.xyz/) e [hassfest](https://developers.home-assistant.io/docs/development_validation/) | Packaging dell'integrazione, validazione HACS e workflow di release. |
| [pytest-homeassistant-custom-component](https://github.com/MatthewFlamm/pytest-homeassistant-custom-component) | Fixture di test di Home Assistant usate dalla suite. |

Le modifiche specifiche del fork sono la modalità raffreddamento, l'entità di
output personalizzata, le stringhe della UI, la documentazione e l'automazione
del repository. Le note di copyright e licenza dell'upstream sono mantenute.

**Vibe coding:** il lavoro specifico del fork è stato sviluppato con iterazione
conversazionale assistita dall'AI. Il maintainer ha definito i requisiti,
fornito il contesto di Home Assistant e hardware e revisionato il risultato;
l'assistente AI ha prodotto le modifiche al codice, i test e la documentazione.
Il progetto upstream è precedente a questo lavoro e non viene presentato come
vibe-coded.

---

## 🛠️ Supporto e sviluppo

- **Repository GitHub**: [https://github.com/kriptos1970/simple_cooler_heater_pid](https://github.com/kriptos1970/simple_cooler_heater_pid)
- **Issue e bug**: [Segnala qui](https://github.com/kriptos1970/simple_cooler_heater_pid/issues)

---

## 🔐 Licenza

Questo repository è distribuito con **Apache License 2.0** (vedi
[LICENSE](LICENSE)). È un fork di
[bvweerd/simple_pid_controller](https://github.com/bvweerd/simple_pid_controller),
anch'esso Apache-2.0; le note di copyright e licenza dell'upstream sono
mantenute. La licenza MIT usata dagli altri progetti di questo account non si
applica a questo repository.

---

## 🔧 Azioni di servizio
Questa integrazione **non espone servizi personalizzati**. Tutte le interazioni
avvengono tramite le entità della UI.
