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
    find_missing_dependencies,
    get_templates,
    get_tex_dependencies,
    tex_check,
)


def main():
    args = PARSER.parse_args()

    match args.command:
        case "build":
            try:
                tex_check()
            except CompilerCheckFailure as e:
                fatal(str(e))

            failures = []
            targets: dict[str, str] = {}
            for identity in args.paths:
                p = Path(identity)
                try:
                    configs = parse_config(p)
                    for language in args.languages or []:
                        if language not in configs:
                            raise ConfigError(
                                f"'{p.name}' does not have '{language}' at meta.languages"
                            )

                    for language, config in configs.items():
                        if args.languages and language not in args.languages:
                            continue
                        for profile in config.profile:
                            target = profile.target_path(language)
                            label = profile.name + (
                                f" ({language})" if language else ""
                            )
                            owner = f"{p.name}: {label}"
                            if target in targets:
                                error(
                                    f"Profile '{owner}' would overwrite "
                                    f"'{targets[target]}' ({target}); "
                                    "set a unique 'slug' on one of them"
                                )
                                failures.append(owner)
                                continue
                            targets[target] = owner
                            info(f"Compiling Profile: {label}")
                            try:
                                pdf = build(config, profile, language)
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

        case "check":
            incomplete = False
            try:
                tex_check()
                for template in get_templates():
                    dependencies = get_tex_dependencies(template)
                    if missing := find_missing_dependencies(dependencies):
                        incomplete = True
                        error(
                            f"Template '{template}' is missing {len(missing)} of "
                            f"{len(dependencies)} TeX dependencies:\n\t- "
                            + "\n\t- ".join(missing)
                        )
                    else:
                        info(
                            f"Template '{template}' has all of its "
                            f"{len(dependencies)} TeX dependencies"
                        )
            except CompilerCheckFailure as e:
                fatal(str(e))

            if incomplete:
                fatal(
                    "Install the missing files with the package manager of "
                    "your system or TeX distribution",
                    code=2,
                )

        case "clean":
            info("Cleaning up all profiles...")
            try:
                cleanup(all=args.all)
            except CleanupFailure as e:
                fatal(str(e))

        case "docs":
            print(render(args.format, Config, args.language))
