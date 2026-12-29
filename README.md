# cvbuilder

Builds CVs from a TOML file, in one or more languages.

![Example CV](docs/images/showcase.png)

## Install

Needs Python 3.14+ and LuaLaTeX.

```sh
uv tool install git+https://github.com/kenielf/cvbuilder
cvbuilder check
```

## Usage

Copy [`identity.toml.example`](identity.toml.example) to `identity.toml`, edit it and run:

```sh
cvbuilder build identity.toml
```

PDFs go to `~/.local/share/cvbuilder`. All fields are listed in the [schema](docs/en/schema.md).
