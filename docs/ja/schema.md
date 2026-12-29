## Config
<a id="config"></a>
設定ファイルのルート。他のすべてのモデルを含みます
### フィールド
- **identity**: `Identity` (参照: [Identity](#Identity))
  - 職務経歴書の本人の個人情報
- **meta**: `Meta (任意)` (参照: [Meta](#Meta))
  - 職務経歴書の生成方法をカスタマイズする設定
- **profile**: `list[Profile]` (参照: [Profile](#Profile))
  - 職務経歴書のプロファイル。それぞれ個別のファイルに生成されます

## Identity
<a id="identity"></a>
職務経歴書の本人を特定する個人情報
### フィールド
- **first_name**: `str`
  - 名
- **family_name**: `str`
  - 姓。短縮時は最後のもの以外が省略されます
- **shorten_name**: `bool`
  - 職務経歴書の見出しで、最後の姓以外をイニシャルにします（例: John R. Doe）。氏名をすべて表示するには false を指定します
  - デフォルト: True
- **family_name_first**: `bool`
  - 日本語のように姓を名の前に書きます。言語ごとに設定できます（例: family_name_first.ja = true）。この設定が有効でない場合、カタカナの氏名は中黒でつながれます
  - デフォルト: False
- **contact**: `Contact (任意)` (参照: [Contact](#Contact))
  - 職務経歴書のタイトルの下に表示される連絡先

## Contact
<a id="contact"></a>
本人への連絡方法。すべてのフィールドは任意です
### フィールド
- **email**: `str (任意)`
  - メールアドレス
- **phone**: `str (任意)`
  - 電話番号。表示したい形式で記入します（例: +55 12 91234-5678）
- **location**: `str (任意)`
  - 居住地（例: São José dos Campos, SP）
- **website**: `str (任意)`
  - 個人サイトまたはポートフォリオの URL
- **github**: `str (任意)`
  - GitHub のユーザー名またはプロフィールの URL
- **linkedin**: `str (任意)`
  - LinkedIn のユーザー名またはプロフィールの URL

## Meta
<a id="meta"></a>
職務経歴書の生成方法をカスタマイズする設定
### フィールド
- **languages**: `list[Literal['de', 'en', 'es', 'fr', 'it', 'ja', 'nl', 'pl', 'pt']] (任意)`
  - 各プロファイルを生成する言語。設定すると、どの値も言語ごとの翻訳を持つテーブルにできます（例: role.en = "Developer"）
- **overrides**: `Overrides (任意)` (参照: [Overrides](#Overrides))
  - テンプレートの値に適用される任意の上書き設定

## Overrides
<a id="overrides"></a>
テンプレートのデフォルトを置き換える値

> **注記:** 使用できるタイトルのキー: document（PDF のタイトル）, skills, languages, experience, projects, education

### フィールド
- **titles**: `dict[str, str] (任意)`
  - セクションのキーと、代わりに表示するタイトルの対応表

## Profile
<a id="profile"></a>
職務経歴書の 1 つのバージョン。1 つの identity に複数作成でき、それぞれ独自のセクションを持ちます
### フィールド
- **name**: `str`
  - プロファイル名。slug が設定されていない場合、出力ファイル名に使われます
- **slug**: `str (任意)`
  - 出力ファイル名の基本部分（接頭辞 cv- と、meta.languages 設定時の言語の接尾辞は含みません）。生成されるすべてのプロファイルで一意でなければなりません
- **section_order**: `list[Literal['skills', 'language', 'experience', 'project', 'education']] (任意)`
  - 最初に表示するセクション（この順序で表示）。省略したセクションはデフォルトの順序で後に続きます: skills, language, experience, project, education
- **skills**: `list[Skills] (任意)` (参照: [Skills](#Skills))
  - カテゴリーごとのスキル一覧
- **language**: `list[Language] (任意)` (参照: [Language](#Language))
  - 語学力
- **experience**: `list[Experience] (任意)` (参照: [Experience](#Experience))
  - 職務経歴
- **project**: `list[Project] (任意)` (参照: [Project](#Project))
  - プロジェクト
- **education**: `list[Education] (任意)` (参照: [Education](#Education))
  - 学歴

## Education
<a id="education"></a>
初等教育から高等教育までの学歴の項目
### フィールド
- **institution**: `str`
  - 学校名または大学名
- **location**: `str`
  - 学校の所在地
- **level**: `str`
  - 学位または教育課程（例: 学士）
- **course**: `str`
  - 学科または課程の名称
- **start**: `str`
  - 開始時期。meta.languages を設定すると、YYYY-MM は言語に合わせた表記になります
- **end**: `str`
  - 修了時期または修了予定時期。形式は start と同じです

## Experience
<a id="experience"></a>
職務経歴の項目。勤務地、終了日、業務内容は任意です
### フィールド
- **at**: `str`
  - 勤務先または委託元の会社
- **role**: `str`
  - 役職・職種
- **location**: `str (任意)`
  - 勤務地
- **start**: `str`
  - 開始時期。meta.languages を設定すると、YYYY-MM は言語に合わせた表記になります
- **end**: `str (任意)`
  - 終了時期。形式は start と同じです。在職中の場合は省略します
- **actions**: `list[str] (任意)`
  - 担当業務と実績。1 項目につき 1 つ

## Language
<a id="language"></a>
語学力の項目。試験の情報は任意です
### フィールド
- **name**: `str`
  - 言語名
- **level**: `str`
  - 習熟度（例: 流暢、初級）
- **test**: `str (任意)`
  - 受験した語学試験の名称（例: TOEFL）
- **test_registration**: `str (任意)`
  - 試験コードの前に表示するラベル（例: 登録番号）
- **test_code**: `str (任意)`
  - 試験結果を証明するコード

## Project
<a id="project"></a>
プロジェクトの項目。現在はソフトウェア向けです。言語は任意です
### フィールド
- **name**: `str`
  - プロジェクト名
- **language**: `str (任意)`
  - 主に使用したプログラミング言語
- **details**: `list[str]`
  - プロジェクトの要点。1 項目につき 1 つ

## Skills
<a id="skills"></a>
カテゴリーごとにまとめたスキルの一覧
### フィールド
- **scope**: `str`
  - スキルが属するカテゴリー
- **values**: `list[str]`
  - このカテゴリーに含まれるスキル
