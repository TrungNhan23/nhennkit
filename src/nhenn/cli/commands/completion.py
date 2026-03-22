import sys

def bash_completion():
    return """
    _nhenn_completion()
    {
        local cur prev opts
        COMPREPLY=()
        cur="${COMP_WORDS[COMP_CWORD]}"
        opts="new build test format"

        if [[ ${COMP_CWORD} == 1 ]]; then
            COMPREPLY=( $(compgen -W "${opts}" -- ${cur}) )
            return 0
        fi
    }
    complete -F _nhenn_completion nhenn
    """

def run(arg, logger):
    if arg.shell == "bash":
        print(bash_completion())
    else:
        logger.error(f"shell completion not supported for {arg.shell}")
        return 1
    return 0