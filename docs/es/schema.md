## Config
<a id="config"></a>
Raíz del archivo de configuración; contiene todos los demás modelos
### Campos
- **identity**: `Identity` (ver [Identity](#Identity))
  - Datos personales del titular del currículum
- **meta**: `Meta (Opcional)` (ver [Meta](#Meta))
  - Ajustes que personalizan cómo se genera el currículum
- **profile**: `list[Profile]` (ver [Profile](#Profile))
  - Perfiles del currículum; cada uno se genera en su propio archivo

## Identity
<a id="identity"></a>
Datos personales que identifican al titular del currículum
### Campos
- **first_name**: `str`
  - Nombre(s) de la persona
- **family_name**: `str`
  - Apellido(s) de la persona; todos menos el último se abrevian en la forma corta
- **shorten_name**: `bool`
  - Abrevia todos los apellidos menos el último en el encabezado del currículum (p. ej., John R. Doe); use false para mostrar el nombre completo
  - Por defecto: True
- **family_name_first**: `bool`
  - Escribe el apellido antes del nombre, como en japonés; se puede definir por idioma (p. ej., family_name_first.ja = true). Los nombres en katakana se unen con un punto medio, salvo que se active esta opción
  - Por defecto: False
- **contact**: `Contact (Opcional)` (ver [Contact](#Contact))
  - Datos de contacto mostrados bajo el título del currículum

## Contact
<a id="contact"></a>
Formas de contactar con el titular del currículum; todos los campos son opcionales
### Campos
- **email**: `str (Opcional)`
  - Dirección de correo electrónico
- **phone**: `str (Opcional)`
  - Número de teléfono, escrito como debe aparecer (p. ej., +55 12 91234-5678)
- **location**: `str (Opcional)`
  - Dónde vive la persona (p. ej., São José dos Campos, SP)
- **website**: `str (Opcional)`
  - URL del sitio web personal o portafolio
- **github**: `str (Opcional)`
  - Nombre de usuario o URL del perfil de GitHub
- **linkedin**: `str (Opcional)`
  - Nombre de usuario o URL del perfil de LinkedIn

## Meta
<a id="meta"></a>
Ajustes que personalizan cómo se genera el currículum
### Campos
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Opcional)`
  - Idiomas en los que se genera cada perfil; cualquier valor puede ser entonces una tabla con una traducción por idioma (p. ej., role.en = "Developer")
- **overrides**: `Overrides (Opcional)` (ver [Overrides](#Overrides))
  - Sustituciones opcionales aplicadas a los valores de la plantilla

## Overrides
<a id="overrides"></a>
Valores que sustituyen a los predeterminados de la plantilla

> **Nota:** Claves de título admitidas: document (título del PDF), skills, languages, experience, projects, education

### Campos
- **titles**: `dict[str, str] (Opcional)`
  - Asocia la clave de una sección con el título mostrado en su lugar

## Profile
<a id="profile"></a>
Una versión del currículum; una identidad puede tener varias, cada una con sus propias secciones
### Campos
- **name**: `str`
  - Nombre del perfil; se usa en el nombre del archivo generado, salvo que se defina slug
- **slug**: `str (Opcional)`
  - Base del nombre del archivo generado (sin el prefijo cv-, ni el sufijo de idioma cuando se define meta.languages); debe ser única entre todos los perfiles generados
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Opcional)`
  - Secciones que se muestran primero, en este orden; las omitidas siguen en el orden predeterminado: skills, language, experience, project, education
- **skills**: `list[Skills] (Opcional)` (ver [Skills](#Skills))
  - Listas de habilidades agrupadas por categoría
- **language**: `list[Language] (Opcional)` (ver [Language](#Language))
  - Dominio de idiomas
- **experience**: `list[Experience] (Opcional)` (ver [Experience](#Experience))
  - Experiencias profesionales
- **project**: `list[Project] (Opcional)` (ver [Project](#Project))
  - Proyectos
- **education**: `list[Education] (Opcional)` (ver [Education](#Education))
  - Formaciones académicas

## Education
<a id="education"></a>
Un curso escolar o universitario, desde la educación primaria hasta la superior
### Campos
- **institution**: `str`
  - Nombre de la escuela o universidad
- **location**: `str`
  - Dónde se encuentra la institución
- **level**: `str`
  - Título o nivel educativo (p. ej., Grado)
- **course**: `str`
  - Nombre del curso o programa
- **start**: `str`
  - Cuándo empezó el curso; AAAA-MM se escribe con palabras cuando se define meta.languages
- **end**: `str`
  - Cuándo terminó o se espera que termine el curso, con el mismo formato que start

## Experience
<a id="experience"></a>
Una experiencia profesional; la ubicación, la fecha de fin y las acciones son opcionales
### Campos
- **at**: `str`
  - Empresa o contratante para quien se realizó el trabajo
- **role**: `str`
  - Puesto ocupado
- **location**: `str (Opcional)`
  - Dónde se realizó el trabajo
- **start**: `str`
  - Cuándo empezó el puesto; AAAA-MM se escribe con palabras cuando se define meta.languages
- **end**: `str (Opcional)`
  - Cuándo terminó el puesto, con el mismo formato que start; omítalo si es el actual
- **actions**: `list[str] (Opcional)`
  - Responsabilidades y logros, uno por elemento

## Language
<a id="language"></a>
El dominio de un idioma; los datos del examen son opcionales
### Campos
- **name**: `str`
  - Nombre del idioma
- **level**: `str`
  - Nivel de dominio (p. ej., Fluido, Básico)
- **test**: `str (Opcional)`
  - Nombre del examen de dominio realizado (p. ej., TOEFL)
- **test_registration**: `str (Opcional)`
  - Etiqueta mostrada antes del código del examen (p. ej., Registro)
- **test_code**: `str (Opcional)`
  - Código que acredita el resultado del examen

## Project
<a id="project"></a>
Un proyecto, actualmente orientado a software; el lenguaje es opcional
### Campos
- **name**: `str`
  - Nombre del proyecto
- **language**: `str (Opcional)`
  - Principal lenguaje de programación utilizado
- **details**: `list[str]`
  - Aspectos destacados del proyecto, uno por elemento

## Skills
<a id="skills"></a>
Una lista de habilidades agrupadas en una categoría
### Campos
- **scope**: `str`
  - Categoría a la que pertenecen las habilidades
- **values**: `list[str]`
  - Habilidades incluidas en esta categoría
