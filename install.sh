#!/bin/sh
set -eu
: "${HOME:?Set HOME to your home directory}"
root=$(CDPATH= cd -P "$(dirname "$0")" && pwd)
src=$root/skills/codefactory
[ -f "$src/SKILL.md" ] || { echo "Missing $src/SKILL.md" >&2; exit 1; }
usage() {
    echo "Usage: ./install.sh [--uninstall] [both|claude|codex]" >&2
    exit 2
}
action=install
if [ "${1:-}" = --uninstall ]; then
    action=remove
    shift
fi
[ "$#" -le 1 ] || usage
claude=$HOME/.claude/skills/codefactory
codex=$HOME/.agents/skills/codefactory
case "${1-both}" in
    both) set -- "$claude" "$codex" ;;
    claude) set -- "$claude" ;;
    codex) set -- "$codex" ;;
    *) usage ;;
esac

# Check every destination before installing either link.
for path do
    if [ -L "$path" ] && [ "$(readlink "$path")" = "$src" ]; then
        continue
    fi
    if [ "$action" = install ] && { [ -e "$path" ] || [ -L "$path" ]; }; then
        echo "Already in use: $path. No links changed." >&2
        exit 1
    fi
done
for path do
    if [ -L "$path" ] && [ "$(readlink "$path")" = "$src" ]; then
        if [ "$action" = remove ]; then
            rm "$path"
            echo "Removed $path"
        else
            echo "Already installed at $path"
        fi
    elif [ "$action" = install ]; then
        mkdir -p "$(dirname "$path")"
        ln -s "$src" "$path"
        echo "Installed at $path"
    fi
done
