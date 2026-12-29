## Config
<a id="config"></a>
Hoofdniveau van het configuratiebestand; bevat alle andere modellen
### Velden
- **identity**: `Identity` (zie [Identity](#Identity))
  - Persoonlijke gegevens van de eigenaar van het cv
- **meta**: `Meta (Optioneel)` (zie [Meta](#Meta))
  - Instellingen die bepalen hoe het cv wordt gegenereerd
- **profile**: `list[Profile]` (zie [Profile](#Profile))
  - Profielen van het cv; elk profiel krijgt een eigen bestand

## Identity
<a id="identity"></a>
Persoonlijke gegevens die de eigenaar van het cv identificeren
### Velden
- **first_name**: `str`
  - Voorna(a)m(en) van de persoon
- **family_name**: `str`
  - Achterna(a)m(en) van de persoon; in de korte vorm worden alle behalve de laatste afgekort
- **shorten_name**: `bool`
  - Kort in de kop van het cv alle achternamen behalve de laatste af (bijv. John R. Doe); gebruik false om de volledige naam te tonen
  - Standaard: True
- **family_name_first**: `bool`
  - Schrijft de achternaam vóór de voornaam, zoals in het Japans; kan per taal worden ingesteld (bijv. family_name_first.ja = true). Namen in katakana worden met een middenpunt verbonden, tenzij deze optie actief is
  - Standaard: False
- **contact**: `Contact (Optioneel)` (zie [Contact](#Contact))
  - Contactgegevens die onder de titel van het cv worden getoond

## Contact
<a id="contact"></a>
Manieren om de eigenaar van het cv te bereiken; alle velden zijn optioneel
### Velden
- **email**: `str (Optioneel)`
  - E-mailadres
- **phone**: `str (Optioneel)`
  - Telefoonnummer, geschreven zoals het moet verschijnen (bijv. +55 12 91234-5678)
- **location**: `str (Optioneel)`
  - Waar de persoon woont (bijv. São José dos Campos, SP)
- **website**: `str (Optioneel)`
  - URL van de persoonlijke website of het portfolio
- **github**: `str (Optioneel)`
  - GitHub-gebruikersnaam of profiel-URL
- **linkedin**: `str (Optioneel)`
  - LinkedIn-naam of profiel-URL

## Meta
<a id="meta"></a>
Instellingen die bepalen hoe het cv wordt gegenereerd
### Velden
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Optioneel)`
  - Talen waarin elk profiel wordt gegenereerd; elke waarde kan dan een tabel zijn met een vertaling per taal (bijv. role.en = "Developer")
- **overrides**: `Overrides (Optioneel)` (zie [Overrides](#Overrides))
  - Optionele vervangingen voor waarden van het sjabloon

## Overrides
<a id="overrides"></a>
Waarden die de standaardwaarden van het sjabloon vervangen

> **Opmerking:** Ondersteunde titelsleutels: document (PDF-titel), skills, languages, experience, projects, education

### Velden
- **titles**: `dict[str, str] (Optioneel)`
  - Koppelt de sleutel van een sectie aan de titel die in plaats daarvan wordt getoond

## Profile
<a id="profile"></a>
Eén versie van het cv; een identiteit kan er meerdere hebben, elk met eigen secties
### Velden
- **name**: `str`
  - Naam van het profiel; wordt gebruikt voor de bestandsnaam, tenzij slug is ingesteld
- **slug**: `str (Optioneel)`
  - Basis van de bestandsnaam (zonder het voorvoegsel cv- en zonder het taalachtervoegsel wanneer meta.languages is ingesteld); moet uniek zijn binnen alle gegenereerde profielen
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Optioneel)`
  - Secties die eerst worden getoond, in deze volgorde; de weggelaten secties volgen in de standaardvolgorde: skills, language, experience, project, education
- **skills**: `list[Skills] (Optioneel)` (zie [Skills](#Skills))
  - Vaardigheden gegroepeerd per categorie
- **language**: `list[Language] (Optioneel)` (zie [Language](#Language))
  - Taalvaardigheden
- **experience**: `list[Experience] (Optioneel)` (zie [Experience](#Experience))
  - Werkervaringen
- **project**: `list[Project] (Optioneel)` (zie [Project](#Project))
  - Projecten
- **education**: `list[Education] (Optioneel)` (zie [Education](#Education))
  - Opleidingen

## Education
<a id="education"></a>
Een school- of universitaire opleiding, van basis- tot hoger onderwijs
### Velden
- **institution**: `str`
  - Naam van de school of universiteit
- **location**: `str`
  - Waar de instelling is gevestigd
- **level**: `str`
  - Diploma of opleidingsniveau (bijv. Bachelor)
- **course**: `str`
  - Naam van de opleiding of het programma
- **start**: `str`
  - Begin van de opleiding; JJJJ-MM wordt voluit geschreven wanneer meta.languages is ingesteld
- **end**: `str`
  - Werkelijk of verwacht einde van de opleiding, in dezelfde notatie als start

## Experience
<a id="experience"></a>
Een werkervaring; de locatie, de einddatum en de activiteiten zijn optioneel
### Velden
- **at**: `str`
  - Bedrijf of opdrachtgever waarvoor het werk is gedaan
- **role**: `str`
  - Beklede functie
- **location**: `str (Optioneel)`
  - Waar het werk plaatsvond
- **start**: `str`
  - Begin van de functie; JJJJ-MM wordt voluit geschreven wanneer meta.languages is ingesteld
- **end**: `str (Optioneel)`
  - Einde van de functie, in dezelfde notatie als start; weglaten als deze nog loopt
- **actions**: `list[str] (Optioneel)`
  - Verantwoordelijkheden en prestaties, één per item

## Language
<a id="language"></a>
Een taalvaardigheid; de gegevens van de toets zijn optioneel
### Velden
- **name**: `str`
  - Naam van de taal
- **level**: `str`
  - Taalniveau (bijv. Vloeiend, Basis)
- **test**: `str (Optioneel)`
  - Naam van de afgelegde taaltoets (bijv. TOEFL)
- **test_registration**: `str (Optioneel)`
  - Label dat vóór de toetscode wordt getoond (bijv. Registratie)
- **test_code**: `str (Optioneel)`
  - Code die het toetsresultaat aantoont

## Project
<a id="project"></a>
Een project, momenteel gericht op software; de taal is optioneel
### Velden
- **name**: `str`
  - Naam van het project
- **language**: `str (Optioneel)`
  - Voornaamste gebruikte programmeertaal
- **details**: `list[str]`
  - Hoogtepunten van het project, één per item

## Skills
<a id="skills"></a>
Een lijst met vaardigheden gegroepeerd in een categorie
### Velden
- **scope**: `str`
  - Categorie waartoe de vaardigheden behoren
- **values**: `list[str]`
  - Vaardigheden in deze categorie
