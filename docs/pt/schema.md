## Config
<a id="config"></a>
Raiz do arquivo de configuração; contém todos os outros modelos
### Campos
- **identity**: `Identity` (ver [Identity](#Identity))
  - Dados pessoais do dono do currículo
- **meta**: `Meta (Opcional)` (ver [Meta](#Meta))
  - Configurações que personalizam como o currículo é gerado
- **profile**: `list[Profile]` (ver [Profile](#Profile))
  - Perfis do currículo; cada um é gerado em seu próprio arquivo

## Identity
<a id="identity"></a>
Dados pessoais que identificam o dono do currículo
### Campos
- **first_name**: `str`
  - Nome(s) da pessoa
- **family_name**: `str`
  - Sobrenome(s) da pessoa; todos, exceto o último, são abreviados na forma curta
- **shorten_name**: `bool`
  - Abrevia todos os sobrenomes, exceto o último, no cabeçalho do currículo (ex.: John R. Doe); use false para mostrar o nome completo
  - Padrão: True
- **family_name_first**: `bool`
  - Escreve o sobrenome antes do nome, como em japonês; pode ser definido por idioma (ex.: family_name_first.ja = true). Nomes em katakana são unidos por um ponto central, a menos que esta opção esteja ativa
  - Padrão: False
- **contact**: `Contact (Opcional)` (ver [Contact](#Contact))
  - Dados de contato mostrados abaixo do título do currículo

## Contact
<a id="contact"></a>
Formas de contatar o dono do currículo; todos os campos são opcionais
### Campos
- **email**: `str (Opcional)`
  - Endereço de e-mail
- **phone**: `str (Opcional)`
  - Número de telefone, escrito como deve aparecer (ex.: +55 12 91234-5678)
- **location**: `str (Opcional)`
  - Onde a pessoa mora (ex.: São José dos Campos, SP)
- **website**: `str (Opcional)`
  - URL do site pessoal ou portfólio
- **github**: `str (Opcional)`
  - Nome de usuário ou URL do perfil no GitHub
- **linkedin**: `str (Opcional)`
  - Nome de usuário ou URL do perfil no LinkedIn

## Meta
<a id="meta"></a>
Configurações que personalizam como o currículo é gerado
### Campos
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (Opcional)`
  - Idiomas em que cada perfil é gerado; qualquer valor pode então ser uma tabela com uma tradução por idioma (ex.: role.en = "Developer")
- **overrides**: `Overrides (Opcional)` (ver [Overrides](#Overrides))
  - Substituições opcionais aplicadas aos valores do modelo

## Overrides
<a id="overrides"></a>
Valores que substituem os padrões do modelo

> **Nota:** Chaves de título aceitas: document (título do PDF), skills, languages, experience, projects, education

### Campos
- **titles**: `dict[str, str] (Opcional)`
  - Associa a chave de uma seção ao título mostrado em seu lugar

## Profile
<a id="profile"></a>
Uma versão do currículo; uma identidade pode ter várias, cada uma com suas próprias seções
### Campos
- **name**: `str`
  - Nome do perfil; usado no nome do arquivo gerado, a menos que slug seja definido
- **slug**: `str (Opcional)`
  - Base do nome do arquivo gerado (sem o prefixo cv-, nem o sufixo de idioma quando meta.languages é definido); deve ser única entre todos os perfis gerados
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (Opcional)`
  - Seções exibidas primeiro, nesta ordem; as omitidas seguem na ordem padrão: skills, language, experience, project, education
- **skills**: `list[Skills] (Opcional)` (ver [Skills](#Skills))
  - Listas de competências agrupadas por categoria
- **language**: `list[Language] (Opcional)` (ver [Language](#Language))
  - Proficiências em idiomas
- **experience**: `list[Experience] (Opcional)` (ver [Experience](#Experience))
  - Experiências profissionais
- **project**: `list[Project] (Opcional)` (ver [Project](#Project))
  - Projetos
- **education**: `list[Education] (Opcional)` (ver [Education](#Education))
  - Formações acadêmicas

## Education
<a id="education"></a>
Um curso escolar ou universitário, do ensino fundamental ao superior
### Campos
- **institution**: `str`
  - Nome da escola ou universidade
- **location**: `str`
  - Onde a instituição está localizada
- **level**: `str`
  - Grau ou nível de ensino (ex.: Bacharelado)
- **course**: `str`
  - Nome do curso ou programa
- **start**: `str`
  - Quando o curso começou; AAAA-MM é escrito por extenso quando meta.languages é definido
- **end**: `str`
  - Quando o curso terminou ou deve terminar, no mesmo formato de start

## Experience
<a id="experience"></a>
Uma experiência profissional; o local, a data de término e as ações são opcionais
### Campos
- **at**: `str`
  - Empresa ou contratante para quem o trabalho foi feito
- **role**: `str`
  - Cargo ocupado
- **location**: `str (Opcional)`
  - Onde o trabalho foi realizado
- **start**: `str`
  - Quando o cargo começou; AAAA-MM é escrito por extenso quando meta.languages é definido
- **end**: `str (Opcional)`
  - Quando o cargo terminou, no mesmo formato de start; omita se for o atual
- **actions**: `list[str] (Opcional)`
  - Responsabilidades e conquistas, uma por item

## Language
<a id="language"></a>
Uma proficiência em um idioma; os dados do teste são opcionais
### Campos
- **name**: `str`
  - Nome do idioma
- **level**: `str`
  - Nível de proficiência (ex.: Fluente, Básico)
- **test**: `str (Opcional)`
  - Nome do teste de proficiência realizado (ex.: TOEFL)
- **test_registration**: `str (Opcional)`
  - Rótulo mostrado antes do código do teste (ex.: Registro)
- **test_code**: `str (Opcional)`
  - Código que comprova o resultado do teste

## Project
<a id="project"></a>
Um projeto, atualmente voltado a software; a linguagem é opcional
### Campos
- **name**: `str`
  - Nome do projeto
- **language**: `str (Opcional)`
  - Principal linguagem de programação usada
- **details**: `list[str]`
  - Destaques do projeto, um por item

## Skills
<a id="skills"></a>
Uma lista de competências agrupadas em uma categoria
### Campos
- **scope**: `str`
  - Categoria à qual as competências pertencem
- **values**: `list[str]`
  - Competências listadas nesta categoria
