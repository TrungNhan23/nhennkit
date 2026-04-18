from __future__ import annotations

import argparse
from pathlib import Path
import sys

import argcomplete
from nhenn import __version__
from nhenn.services import logo_runner
from nhenn.cli.commands import build as build_cmd
from nhenn.cli.commands import clang_format as format_cmd
from nhenn.cli.commands import clang_tidy as tidy_check_cmd
from nhenn.cli.commands import new as new_cmd
from nhenn.cli.commands import test as test_cmd
from nhenn.cli.commands import completion as completion_cmd
from nhenn.cli.commands import setup as setup_cmd
from nhenn.domain.errors import NhennError
from nhenn.utils.logging import Logger


def _templates_root() -> Path:
    return Path(__file__).resolve().parents[1] / "templates"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="nhennKit", description="NhennKit CLI")
    parser.add_argument("--version", action="version", version=f"nhenn {__version__}")
    parser.add_argument("--verbose", action="store_true", help="enable verbose output")
    parser.add_argument("--quiet", action="store_true", help="reduce non-essential output")

    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new", help="create a new project")
    new_parser.add_argument("--name", required=True, help="name of the project")
    new_parser.add_argument("--type", choices=["app", "lib"], default="app", help="type of the project")
    new_parser.add_argument("--template", default="default", help="template to use for the project")
    new_parser.add_argument("--dir", required=True, help="directory where the project will be created")
    # new_parser.add_argument("-h", "--help", action="help", help="show this help message and exit")
    new_parser.set_defaults(handler=lambda args, logger: new_cmd.run(args, logger, _templates_root()))

    build_parser_ = subparsers.add_parser("build", help="configure and build the project")
    build_parser_.add_argument("--build-dir", default=None, help="directory where the build files will be created")
    build_parser_.add_argument("--clean", action="store_true", help="clean the build directory before building")
    build_parser_.add_argument("-j", "--jobs", type=int, default=None, help="number of parallel jobs to use")
    build_parser_.set_defaults(handler=build_cmd.run)

    test_parser = subparsers.add_parser("test", help="build and run tests")
    test_parser.add_argument("--build-dir", default=None, help="directory where the build files are located")
    test_parser.add_argument("--no-build", action="store_true", help="skip the build step")
    test_parser.add_argument("--verbose", action="store_true", help="enable verbose output")
    test_parser.set_defaults(handler=test_cmd.run)

    format_parser = subparsers.add_parser("format", help="run clang-format")
    format_parser.add_argument("--check", action="store_true", help="check formatting without making changes")
    format_parser.add_argument("--files", nargs="+", help="files to format")
    format_parser.set_defaults(handler=format_cmd.run)

    tidy_check_parser = subparsers.add_parser("tidy", help="run clang-tidy")
    tidy_check_parser.add_argument("--fix", action="store_true", help="apply fixes automatically")
    tidy_check_parser.add_argument("--files", nargs="+", help="files to check")
    tidy_check_parser.set_defaults(handler=tidy_check_cmd.run)

    completion_parser = subparsers.add_parser("completion", help="print shell completion activation instructions")
    completion_parser.add_argument("--shell", choices=["bash", "zsh", "fish"], default="bash")
    completion_parser.set_defaults(handler=completion_cmd.run)

    setup_parser = subparsers.add_parser("setup", help="setup project dependencies(currently it not be implemented and can be used in version 1.2.0+)")
    setup_parser.set_defaults(handler=setup_cmd.run)

    argcomplete.autocomplete(parser)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    logger = Logger(verbose=getattr(args, "verbose", False), quiet=getattr(args, "quiet", False))
    
    if args.command != "help" or args.command is not None:
        logo_runner.run_logo(logger)
    
    try:
        return args.handler(args, logger)
    except NhennError as exc:
        logger.error(f"error: {exc.message}")
        if exc.cause:
            logger.error(f"cause: {exc.cause}")
        if exc.hint:
            logger.error(f"hint: {exc.hint}")
        return exc.exit_code
    except KeyboardInterrupt:
        logger.error("error: interrupted")
        return 130


if __name__ == "__main__":
    sys.exit(main())
