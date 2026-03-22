from nhenn.cli.main import build_parser


def test_parser_builds() -> None:
    parser = build_parser()
    args = parser.parse_args([
        "new",
        "--name", "hello",
        "--dir", "/tmp/hello"
    ])
    assert args.command == "new"
    assert args.name == "hello"
    assert args.dir == "/tmp/hello"
