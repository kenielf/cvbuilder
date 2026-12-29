## Config
<a id="config"></a>
Radice del file di configurazione; contiene tutti gli altri modelli
### Campi
- **identity**: `Identity` (vedi [Identity](#Identity))
  - Dati personali del titolare del curriculum
- **meta**: `Meta (Opzionale)` (vedi [Meta](#Meta))
  - Impostazioni che personalizzano la generazione del curriculum
- **profile**: `list[Profile]` (vedi [Profile](#Profile))
  - Profili del curriculum; ognuno viene generato in un proprio file

## Identity
<a id="identity"></a>
Dati personali che identificano il titolare del curriculum
### Campi
- **first_name**: `str`
  - Nome/i della persona
- **family_name**: `str`
  - Cognome/i della persona; nella forma breve tutti tranne l'ultimo sono abbreviati
- **shorten_name**: `bool`
  - Abbrevia tutti i cognomi tranne l'ultimo nell'intestazione del curriculum (es. John R. Doe); usa false per mostrare il nome completo
  - Predefinito: True
- **family_name_first**: `bool`
  - Scrive il cognome prima del nome, come in giapponese; può essere impostato per lingua (es. family_name_first.ja = true). I nomi in katakana sono uniti da un punto mediano, a meno che questa opzione non sia attiva
  - Predefinito: False
- **contact**: `Contact (Opzionale)` (vedi [Contact](#Contact))
  - Contatti mostrati sotto il titolo del curriculum

## Contact
<a id="contact"></a>
Modi per contattare il titolare del curriculum; tutti i campi sono opzionali
### Campi
- **email**: `str (Opzionale)`
  - Indirizzo e-mail
- **phone**: `str (Opzionale)`
  - Numero di telefono, scritto come deve apparire (es. +55 12 91234-5678)
- **location**: `str (Opzionale)`
  - Dove vive la persona (es. São José dos Campos, SP)
- **website**: `str (Opzionale)`
  - URL del sito personale o del portfolio
- **github**: `str (Opzionale)`
  - Nome utente o URL del profilo GitHub
- **linkedin**: `str (Opzionale)`
  - Nome utente o URL del profilo LinkedIn

## Meta
<a id="meta"></a>
Impostazioni che personalizzano la generazione del curriculum
### Campi
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Opzionale)`
  - Lingue in cui viene generato ogni profilo; qualsiasi valore può quindi essere una tabella con una traduzione per lingua (es. role.en = "Developer")
- **overrides**: `Overrides (Opzionale)` (vedi [Overrides](#Overrides))
  - Sostituzioni opzionali applicate ai valori del modello

## Overrides
<a id="overrides"></a>
Valori che sostituiscono quelli predefiniti del modello

> **Nota:** Chiavi dei titoli supportate: document (titolo del PDF), skills, languages, experience, projects, education

### Campi
- **titles**: `dict[str, str] (Opzionale)`
  - Associa la chiave di una sezione al titolo mostrato al suo posto

## Profile
<a id="profile"></a>
Una versione del curriculum; un'identità può averne diverse, ognuna con le proprie sezioni
### Campi
- **name**: `str`
  - Nome del profilo; usato per il nome del file generato, a meno che slug non sia impostato
- **slug**: `str (Opzionale)`
  - Base del nome del file generato (senza il prefisso cv-, né il suffisso della lingua quando meta.languages è impostato); deve essere unica tra tutti i profili generati
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Opzionale)`
  - Sezioni da mostrare per prime, in questo ordine; quelle omesse seguono nell'ordine predefinito: skills, language, experience, project, education
- **skills**: `list[Skills] (Opzionale)` (vedi [Skills](#Skills))
  - Elenchi di competenze raggruppate per categoria
- **language**: `list[Language] (Opzionale)` (vedi [Language](#Language))
  - Competenze linguistiche
- **experience**: `list[Experience] (Opzionale)` (vedi [Experience](#Experience))
  - Esperienze professionali
- **project**: `list[Project] (Opzionale)` (vedi [Project](#Project))
  - Progetti
- **education**: `list[Education] (Opzionale)` (vedi [Education](#Education))
  - Percorsi di formazione

## Education
<a id="education"></a>
Un percorso scolastico o universitario, dall'istruzione primaria a quella superiore
### Campi
- **institution**: `str`
  - Nome della scuola o dell'università
- **location**: `str`
  - Dove si trova l'istituto
- **level**: `str`
  - Titolo o livello di studio (es. Laurea triennale)
- **course**: `str`
  - Nome del corso o del programma
- **start**: `str`
  - Inizio del corso; AAAA-MM viene scritto per esteso quando meta.languages è impostato
- **end**: `str`
  - Fine effettiva o prevista del corso, nello stesso formato di start

## Experience
<a id="experience"></a>
Un'esperienza professionale; il luogo, la data di fine e le attività sono opzionali
### Campi
- **at**: `str`
  - Azienda o committente per cui è stato svolto il lavoro
- **role**: `str`
  - Posizione ricoperta
- **location**: `str (Opzionale)`
  - Dove si è svolto il lavoro
- **start**: `str`
  - Inizio dell'incarico; AAAA-MM viene scritto per esteso quando meta.languages è impostato
- **end**: `str (Opzionale)`
  - Fine dell'incarico, nello stesso formato di start; da omettere se è in corso
- **actions**: `list[str] (Opzionale)`
  - Responsabilità e risultati, uno per elemento

## Language
<a id="language"></a>
Una competenza linguistica; i dati del test sono opzionali
### Campi
- **name**: `str`
  - Nome della lingua
- **level**: `str`
  - Livello di competenza (es. Fluente, Base)
- **test**: `str (Opzionale)`
  - Nome del test linguistico sostenuto (es. TOEFL)
- **test_registration**: `str (Opzionale)`
  - Etichetta mostrata prima del codice del test (es. Registrazione)
- **test_code**: `str (Opzionale)`
  - Codice che attesta il risultato del test

## Project
<a id="project"></a>
Un progetto, attualmente orientato al software; il linguaggio è opzionale
### Campi
- **name**: `str`
  - Nome del progetto
- **language**: `str (Opzionale)`
  - Principale linguaggio di programmazione usato
- **details**: `list[str]`
  - Punti salienti del progetto, uno per elemento

## Skills
<a id="skills"></a>
Un elenco di competenze raggruppate in una categoria
### Campi
- **scope**: `str`
  - Categoria a cui appartengono le competenze
- **values**: `list[str]`
  - Competenze di questa categoria
