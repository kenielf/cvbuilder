from pathlib import Path

from cvbuilder.args import PARSER
from cvbuilder.config import ConfigError, parse_config
from cvbuilder.docs import render
from cvbuilder.logs import error, fatal, info
from cvbuilder.models.config import Config
from cvbuilder.tex import (
    CleanupFailure,
    CompilationFailure,
    CompilerCheckFailure,
    build,
    cleanup,
    tex_check,
)


def main():
    args = PARSER.parse_args()

    try:
        tex_check()
    except CompilerCheckFailure as e:
        fatal(str(e))

    match args.command:
        case "build":
            failures = []
            targets: dict[str, str] = {}
            for identity in args.paths:
                p = Path(identity)
                try:
                    config = parse_config(p)

                    for profile in config.profile:
                        target = profile.target_path()
                        owner = f"{p.name}: {profile.name}"
                        if target in targets:
                            error(
                                f"Profile '{owner}' would overwrite '{targets[target]}' "
                                f"({target}); set a unique 'slug' on one of them"
                            )
                            failures.append(owner)
                            continue
                        targets[target] = owner
                        info(f"Compiling Profile: {profile.name}")
                        try:
                            pdf = build(config, profile)
                            info(f"Saved to {pdf}")
                        except CompilationFailure as e:
                            error(str(e))
                            failures.append(owner)
                except ConfigError as e:
                    error(f"{type(e).__name__}: {e}")
                    failures.append(p.name)
                    continue

            if failures:
                fatal("One or more compilations failed", code=2)

        case "clean":
            info("Cleaning up all profiles...")
            try:
                cleanup(all=args.all)
            except CleanupFailure as e:
                fatal(str(e))

        case "docs":
            print(render(args.format, Config))
