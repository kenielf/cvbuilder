## Config
<a id="config"></a>
Racine du fichier de configuration ; contient tous les autres modèles
### Champs
- **identity**: `Identity` (voir [Identity](#Identity))
  - Informations personnelles du titulaire du CV
- **meta**: `Meta (Facultatif)` (voir [Meta](#Meta))
  - Paramètres qui personnalisent la génération du CV
- **profile**: `list[Profile]` (voir [Profile](#Profile))
  - Profils du CV ; chacun est généré dans son propre fichier

## Identity
<a id="identity"></a>
Informations personnelles qui identifient le titulaire du CV
### Champs
- **first_name**: `str`
  - Prénom(s) de la personne
- **family_name**: `str`
  - Nom(s) de famille de la personne ; tous sauf le dernier sont abrégés dans la forme courte
- **shorten_name**: `bool`
  - Abrège tous les noms de famille sauf le dernier dans l'en-tête du CV (p. ex. John R. Doe) ; utilisez false pour afficher le nom complet
  - Par défaut: True
- **family_name_first**: `bool`
  - Écrit le nom de famille avant le prénom, comme en japonais ; peut être défini par langue (p. ex. family_name_first.ja = true). Les noms en katakana sont reliés par un point médian, sauf si cette option est activée
  - Par défaut: False
- **contact**: `Contact (Facultatif)` (voir [Contact](#Contact))
  - Coordonnées affichées sous le titre du CV

## Contact
<a id="contact"></a>
Moyens de contacter le titulaire du CV ; tous les champs sont facultatifs
### Champs
- **email**: `str (Facultatif)`
  - Adresse e-mail
- **phone**: `str (Facultatif)`
  - Numéro de téléphone, écrit tel qu'il doit apparaître (p. ex. +55 12 91234-5678)
- **location**: `str (Facultatif)`
  - Lieu de résidence de la personne (p. ex. São José dos Campos, SP)
- **website**: `str (Facultatif)`
  - URL du site personnel ou du portfolio
- **github**: `str (Facultatif)`
  - Nom d'utilisateur ou URL du profil GitHub
- **linkedin**: `str (Facultatif)`
  - Identifiant ou URL du profil LinkedIn

## Meta
<a id="meta"></a>
Paramètres qui personnalisent la génération du CV
### Champs
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Facultatif)`
  - Langues dans lesquelles chaque profil est généré ; toute valeur peut alors être une table avec une traduction par langue (p. ex. role.en = "Developer")
- **overrides**: `Overrides (Facultatif)` (voir [Overrides](#Overrides))
  - Remplacements facultatifs appliqués aux valeurs du modèle

## Overrides
<a id="overrides"></a>
Valeurs qui remplacent celles par défaut du modèle

> **Remarque:** Clés de titre prises en charge : document (titre du PDF), skills, languages, experience, projects, education

### Champs
- **titles**: `dict[str, str] (Facultatif)`
  - Associe la clé d'une section au titre affiché à sa place

## Profile
<a id="profile"></a>
Une version du CV ; une identité peut en avoir plusieurs, chacune avec ses propres sections
### Champs
- **name**: `str`
  - Nom du profil ; utilisé pour le nom du fichier généré, sauf si slug est défini
- **slug**: `str (Facultatif)`
  - Base du nom du fichier généré (sans le préfixe cv-, ni le suffixe de langue lorsque meta.languages est défini) ; doit être unique parmi tous les profils générés
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Facultatif)`
  - Sections à afficher en premier, dans cet ordre ; celles qui sont omises suivent dans l'ordre par défaut: skills, language, experience, project, education
- **skills**: `list[Skills] (Facultatif)` (voir [Skills](#Skills))
  - Listes de compétences regroupées par catégorie
- **language**: `list[Language] (Facultatif)` (voir [Language](#Language))
  - Compétences linguistiques
- **experience**: `list[Experience] (Facultatif)` (voir [Experience](#Experience))
  - Expériences professionnelles
- **project**: `list[Project] (Facultatif)` (voir [Project](#Project))
  - Projets
- **education**: `list[Education] (Facultatif)` (voir [Education](#Education))
  - Formations

## Education
<a id="education"></a>
Une formation scolaire ou universitaire, du primaire au supérieur
### Champs
- **institution**: `str`
  - Nom de l'école ou de l'université
- **location**: `str`
  - Lieu où se trouve l'établissement
- **level**: `str`
  - Diplôme ou niveau d'études (p. ex. Licence)
- **course**: `str`
  - Nom du cursus ou du programme
- **start**: `str`
  - Début de la formation ; AAAA-MM est écrit en toutes lettres lorsque meta.languages est défini
- **end**: `str`
  - Fin réelle ou prévue de la formation, au même format que start

## Experience
<a id="experience"></a>
Une expérience professionnelle ; le lieu, la date de fin et les actions sont facultatifs
### Champs
- **at**: `str`
  - Entreprise ou client pour qui le travail a été effectué
- **role**: `str`
  - Poste occupé
- **location**: `str (Facultatif)`
  - Lieu où le travail a été effectué
- **start**: `str`
  - Début du poste ; AAAA-MM est écrit en toutes lettres lorsque meta.languages est défini
- **end**: `str (Facultatif)`
  - Fin du poste, au même format que start ; à omettre si le poste est en cours
- **actions**: `list[str] (Facultatif)`
  - Responsabilités et réalisations, une par élément

## Language
<a id="language"></a>
La maîtrise d'une langue ; les informations sur le test sont facultatives
### Champs
- **name**: `str`
  - Nom de la langue
- **level**: `str`
  - Niveau de maîtrise (p. ex. Courant, Notions)
- **test**: `str (Facultatif)`
  - Nom du test de langue passé (p. ex. TOEFL)
- **test_registration**: `str (Facultatif)`
  - Libellé affiché avant le code du test (p. ex. Inscription)
- **test_code**: `str (Facultatif)`
  - Code qui atteste le résultat du test

## Project
<a id="project"></a>
Un projet, actuellement orienté logiciel ; le langage est facultatif
### Champs
- **name**: `str`
  - Nom du projet
- **language**: `str (Facultatif)`
  - Principal langage de programmation utilisé
- **details**: `list[str]`
  - Points forts du projet, un par élément

## Skills
<a id="skills"></a>
Une liste de compétences regroupées dans une catégorie
### Champs
- **scope**: `str`
  - Catégorie à laquelle appartiennent les compétences
- **values**: `list[str]`
  - Compétences de cette catégorie
