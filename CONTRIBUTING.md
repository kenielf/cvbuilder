# Contributing

Open an issue before working on anything big.

## Setup

```sh
git clone -b next https://github.com/kenielf/cvbuilder
cd cvbuilder
python -m venv .venv
source .venv/bin/activate
pip install -e . black isort
```

## Pull requests

1. Branch from `next` as `gh-<issue>-<description>`
2. Use [conventional commits](https://www.conventionalcommits.org), e.g. `feat(cli): add check command`
3. Run `./lint.sh`, and `./docs.py` if you changed a model or the CLI help
4. Build `identity.toml.example` and check the PDFs
5. Open the PR to `next`

For new languages, see [I18N.md](docs/I18N.md).
