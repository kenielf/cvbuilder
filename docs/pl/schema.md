## Config
<a id="config"></a>
Główny element pliku konfiguracyjnego; zawiera wszystkie pozostałe modele
### Pola
- **identity**: `Identity` (zobacz [Identity](#Identity))
  - Dane osobowe właściciela CV
- **meta**: `Meta (Opcjonalne)` (zobacz [Meta](#Meta))
  - Ustawienia określające sposób generowania CV
- **profile**: `list[Profile]` (zobacz [Profile](#Profile))
  - Profile CV; każdy jest generowany do osobnego pliku

## Identity
<a id="identity"></a>
Dane osobowe identyfikujące właściciela CV
### Pola
- **first_name**: `str`
  - Imię (imiona) osoby
- **family_name**: `str`
  - Nazwisko (nazwiska) osoby; w formie skróconej wszystkie oprócz ostatniego są skracane
- **shorten_name**: `bool`
  - Skraca w nagłówku CV wszystkie nazwiska oprócz ostatniego (np. John R. Doe); ustaw false, aby wyświetlić pełne imię i nazwisko
  - Domyślnie: True
- **family_name_first**: `bool`
  - Zapisuje nazwisko przed imieniem, jak w języku japońskim; można ustawić osobno dla każdego języka (np. family_name_first.ja = true). Nazwiska w katakanie są łączone kropką środkową, chyba że ta opcja jest włączona
  - Domyślnie: False
- **contact**: `Contact (Opcjonalne)` (zobacz [Contact](#Contact))
  - Dane kontaktowe wyświetlane pod tytułem CV

## Contact
<a id="contact"></a>
Sposoby kontaktu z właścicielem CV; wszystkie pola są opcjonalne
### Pola
- **email**: `str (Opcjonalne)`
  - Adres e-mail
- **phone**: `str (Opcjonalne)`
  - Numer telefonu zapisany tak, jak ma się pojawić (np. +55 12 91234-5678)
- **location**: `str (Opcjonalne)`
  - Miejsce zamieszkania osoby (np. São José dos Campos, SP)
- **website**: `str (Opcjonalne)`
  - Adres URL strony osobistej lub portfolio
- **github**: `str (Opcjonalne)`
  - Nazwa użytkownika lub adres URL profilu GitHub
- **linkedin**: `str (Opcjonalne)`
  - Nazwa lub adres URL profilu LinkedIn

## Meta
<a id="meta"></a>
Ustawienia określające sposób generowania CV
### Pola
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Opcjonalne)`
  - Języki, w których generowany jest każdy profil; każda wartość może być wtedy tabelą z tłumaczeniem dla każdego języka (np. role.en = "Developer")
- **overrides**: `Overrides (Opcjonalne)` (zobacz [Overrides](#Overrides))
  - Opcjonalne zamienniki wartości szablonu

## Overrides
<a id="overrides"></a>
Wartości zastępujące domyślne wartości szablonu

> **Uwaga:** Obsługiwane klucze tytułów: document (tytuł pliku PDF), skills, languages, experience, projects, education

### Pola
- **titles**: `dict[str, str] (Opcjonalne)`
  - Przypisuje kluczowi sekcji tytuł wyświetlany w jego miejscu

## Profile
<a id="profile"></a>
Jedna wersja CV; tożsamość może mieć ich kilka, każdą z własnymi sekcjami
### Pola
- **name**: `str`
  - Nazwa profilu; używana w nazwie pliku wynikowego, chyba że ustawiono slug
- **slug**: `str (Opcjonalne)`
  - Podstawa nazwy pliku wynikowego (bez przedrostka cv- oraz bez przyrostka języka, gdy ustawiono meta.languages); musi być unikalna wśród wszystkich generowanych profili
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Opcjonalne)`
  - Sekcje wyświetlane jako pierwsze, w tej kolejności; pominięte następują w kolejności domyślnej: skills, language, experience, project, education
- **skills**: `list[Skills] (Opcjonalne)` (zobacz [Skills](#Skills))
  - Listy umiejętności pogrupowane według kategorii
- **language**: `list[Language] (Opcjonalne)` (zobacz [Language](#Language))
  - Znajomość języków
- **experience**: `list[Experience] (Opcjonalne)` (zobacz [Experience](#Experience))
  - Doświadczenia zawodowe
- **project**: `list[Project] (Opcjonalne)` (zobacz [Project](#Project))
  - Projekty
- **education**: `list[Education] (Opcjonalne)` (zobacz [Education](#Education))
  - Etapy edukacji

## Education
<a id="education"></a>
Nauka w szkole lub na uczelni, od podstawowej po wyższą
### Pola
- **institution**: `str`
  - Nazwa szkoły lub uczelni
- **location**: `str`
  - Lokalizacja placówki
- **level**: `str`
  - Stopień lub poziom wykształcenia (np. Licencjat)
- **course**: `str`
  - Nazwa kierunku lub programu
- **start**: `str`
  - Początek nauki; RRRR-MM jest zapisywane słownie, gdy ustawiono meta.languages
- **end**: `str`
  - Faktyczny lub przewidywany koniec nauki, w tym samym formacie co start

## Experience
<a id="experience"></a>
Doświadczenie zawodowe; miejsce, data zakończenia i działania są opcjonalne
### Pola
- **at**: `str`
  - Firma lub zleceniodawca, dla którego wykonywano pracę
- **role**: `str`
  - Zajmowane stanowisko
- **location**: `str (Opcjonalne)`
  - Miejsce wykonywania pracy
- **start**: `str`
  - Początek pracy na stanowisku; RRRR-MM jest zapisywane słownie, gdy ustawiono meta.languages
- **end**: `str (Opcjonalne)`
  - Koniec pracy na stanowisku, w tym samym formacie co start; pomiń, jeśli nadal trwa
- **actions**: `list[str] (Opcjonalne)`
  - Obowiązki i osiągnięcia, po jednym na element

## Language
<a id="language"></a>
Znajomość języka; dane egzaminu są opcjonalne
### Pola
- **name**: `str`
  - Nazwa języka
- **level**: `str`
  - Poziom znajomości (np. Biegły, Podstawowy)
- **test**: `str (Opcjonalne)`
  - Nazwa zdanego egzaminu językowego (np. TOEFL)
- **test_registration**: `str (Opcjonalne)`
  - Etykieta wyświetlana przed kodem egzaminu (np. Rejestracja)
- **test_code**: `str (Opcjonalne)`
  - Kod potwierdzający wynik egzaminu

## Project
<a id="project"></a>
Projekt, obecnie ukierunkowany na oprogramowanie; język jest opcjonalny
### Pola
- **name**: `str`
  - Nazwa projektu
- **language**: `str (Opcjonalne)`
  - Główny użyty język programowania
- **details**: `list[str]`
  - Najważniejsze cechy projektu, po jednej na element

## Skills
<a id="skills"></a>
Lista umiejętności zgrupowanych w kategorii
### Pola
- **scope**: `str`
  - Kategoria, do której należą umiejętności
- **values**: `list[str]`
  - Umiejętności w tej kategorii
