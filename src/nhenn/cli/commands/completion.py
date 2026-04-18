
_ACTIVATE_INSTRUCTIONS = {
    "bash": 'eval "$(register-python-argcomplete nhenn)"',
    "zsh": 'eval "$(register-python-argcomplete nhenn)"',
    "fish": "register-python-argcomplete --shell fish nhenn | source",
}

_PROFILE_FILE = {
    "bash": "~/.bashrc",
    "zsh": "~/.zshrc",
    "fish": "~/.config/fish/config.fish",
}


def run(arg, logger):
    shell = arg.shell
    cmd = _ACTIVATE_INSTRUCTIONS.get(shell)
    if cmd is None:
        logger.error(f"shell completion not supported for {shell}")
        return 1

    profile = _PROFILE_FILE[shell]
    print(f"# Add this line to your {profile} to enable tab completion:")
    print(f"  {cmd}")
    print()
    print("# Or activate for the current session only:")
    print(f"  {cmd}")
    return 0