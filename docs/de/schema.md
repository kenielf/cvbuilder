## Config
<a id="config"></a>
Wurzel der Konfigurationsdatei; enthält alle anderen Modelle
### Felder
- **identity**: `Identity` (siehe [Identity](#Identity))
  - Persönliche Daten des Lebenslaufinhabers
- **meta**: `Meta (Optional)` (siehe [Meta](#Meta))
  - Einstellungen, die die Erstellung des Lebenslaufs anpassen
- **profile**: `list[Profile]` (siehe [Profile](#Profile))
  - Profile des Lebenslaufs; jedes wird in einer eigenen Datei erstellt

## Identity
<a id="identity"></a>
Persönliche Daten, die den Lebenslaufinhaber identifizieren
### Felder
- **first_name**: `str`
  - Vorname(n) der Person
- **family_name**: `str`
  - Nachname(n) der Person; in der Kurzform werden alle außer dem letzten abgekürzt
- **shorten_name**: `bool`
  - Kürzt in der Kopfzeile des Lebenslaufs alle Nachnamen außer dem letzten ab (z. B. John R. Doe); mit false wird der vollständige Name angezeigt
  - Standard: True
- **family_name_first**: `bool`
  - Schreibt den Nachnamen vor den Vornamen, wie im Japanischen; kann pro Sprache festgelegt werden (z. B. family_name_first.ja = true). Namen in Katakana werden mit einem Mittelpunkt verbunden, sofern diese Option nicht aktiv ist
  - Standard: False
- **contact**: `Contact (Optional)` (siehe [Contact](#Contact))
  - Kontaktdaten, die unter dem Titel des Lebenslaufs angezeigt werden

## Contact
<a id="contact"></a>
Kontaktmöglichkeiten des Lebenslaufinhabers; alle Felder sind optional
### Felder
- **email**: `str (Optional)`
  - E-Mail-Adresse
- **phone**: `str (Optional)`
  - Telefonnummer, so geschrieben, wie sie erscheinen soll (z. B. +55 12 91234-5678)
- **location**: `str (Optional)`
  - Wohnort der Person (z. B. São José dos Campos, SP)
- **website**: `str (Optional)`
  - URL der persönlichen Website oder des Portfolios
- **github**: `str (Optional)`
  - GitHub-Benutzername oder Profil-URL
- **linkedin**: `str (Optional)`
  - LinkedIn-Name oder Profil-URL

## Meta
<a id="meta"></a>
Einstellungen, die die Erstellung des Lebenslaufs anpassen
### Felder
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Optional)`
  - Sprachen, in denen jedes Profil erstellt wird; jeder Wert kann dann eine Tabelle mit einer Übersetzung pro Sprache sein (z. B. role.en = "Developer")
- **overrides**: `Overrides (Optional)` (siehe [Overrides](#Overrides))
  - Optionale Ersetzungen für Werte der Vorlage

## Overrides
<a id="overrides"></a>
Werte, die die Standardwerte der Vorlage ersetzen

> **Hinweis:** Unterstützte Titelschlüssel: document (PDF-Titel), skills, languages, experience, projects, education

### Felder
- **titles**: `dict[str, str] (Optional)`
  - Ordnet dem Schlüssel eines Abschnitts den stattdessen angezeigten Titel zu

## Profile
<a id="profile"></a>
Eine Version des Lebenslaufs; eine Identität kann mehrere haben, jede mit eigenen Abschnitten
### Felder
- **name**: `str`
  - Name des Profils; wird für den Dateinamen verwendet, sofern slug nicht gesetzt ist
- **slug**: `str (Optional)`
  - Basis des Dateinamens (ohne das Präfix cv- und ohne das Sprachsuffix, wenn meta.languages gesetzt ist); muss unter allen erstellten Profilen eindeutig sein
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Optional)`
  - Abschnitte, die zuerst in dieser Reihenfolge angezeigt werden; die übrigen folgen in der Standardreihenfolge: skills, language, experience, project, education
- **skills**: `list[Skills] (Optional)` (siehe [Skills](#Skills))
  - Nach Kategorie gruppierte Kenntnisse
- **language**: `list[Language] (Optional)` (siehe [Language](#Language))
  - Sprachkenntnisse
- **experience**: `list[Experience] (Optional)` (siehe [Experience](#Experience))
  - Berufserfahrungen
- **project**: `list[Project] (Optional)` (siehe [Project](#Project))
  - Projekte
- **education**: `list[Education] (Optional)` (siehe [Education](#Education))
  - Ausbildungen

## Education
<a id="education"></a>
Eine schulische oder universitäre Ausbildung, von der Grundschule bis zur Hochschule
### Felder
- **institution**: `str`
  - Name der Schule oder Universität
- **location**: `str`
  - Ort der Einrichtung
- **level**: `str`
  - Abschluss oder Bildungsniveau (z. B. Bachelor)
- **course**: `str`
  - Name des Studiengangs oder Programms
- **start**: `str`
  - Beginn der Ausbildung; JJJJ-MM wird ausgeschrieben, wenn meta.languages gesetzt ist
- **end**: `str`
  - Tatsächliches oder voraussichtliches Ende der Ausbildung, im gleichen Format wie start

## Experience
<a id="experience"></a>
Eine Berufserfahrung; Ort, Enddatum und Tätigkeiten sind optional
### Felder
- **at**: `str`
  - Unternehmen oder Auftraggeber, für das bzw. den gearbeitet wurde
- **role**: `str`
  - Ausgeübte Position
- **location**: `str (Optional)`
  - Ort, an dem gearbeitet wurde
- **start**: `str`
  - Beginn der Position; JJJJ-MM wird ausgeschrieben, wenn meta.languages gesetzt ist
- **end**: `str (Optional)`
  - Ende der Position, im gleichen Format wie start; weglassen, wenn sie noch andauert
- **actions**: `list[str] (Optional)`
  - Aufgaben und Erfolge, je einer pro Eintrag

## Language
<a id="language"></a>
Eine Sprachkenntnis; die Angaben zum Test sind optional
### Felder
- **name**: `str`
  - Name der Sprache
- **level**: `str`
  - Sprachniveau (z. B. Fließend, Grundkenntnisse)
- **test**: `str (Optional)`
  - Name des abgelegten Sprachtests (z. B. TOEFL)
- **test_registration**: `str (Optional)`
  - Bezeichnung vor dem Testcode (z. B. Registrierung)
- **test_code**: `str (Optional)`
  - Code, der das Testergebnis belegt

## Project
<a id="project"></a>
Ein Projekt, derzeit auf Software ausgerichtet; die Sprache ist optional
### Felder
- **name**: `str`
  - Name des Projekts
- **language**: `str (Optional)`
  - Hauptsächlich verwendete Programmiersprache
- **details**: `list[str]`
  - Höhepunkte des Projekts, je einer pro Eintrag

## Skills
<a id="skills"></a>
Eine Liste von Kenntnissen, die in einer Kategorie zusammengefasst sind
### Felder
- **scope**: `str`
  - Kategorie, zu der die Kenntnisse gehören
- **values**: `list[str]`
  - Kenntnisse in dieser Kategorie
