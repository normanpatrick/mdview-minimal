#!/bin/bash

function n2_mdview() {
    local BASEDIR=$HOME/.local/mdview-minimal
    local script_path="${BASEDIR}/mdserve.py"
    local assets_path="${BASEDIR}/md-assets"

    local dir="."
    local port="8080"
    local OPTIND=1
    local opt

    _n2_mdview_help() {
        cat << 'EOF'
Usage: n2_mdview [-d directory] [-p port] [-h|--help]
  -d    Directory to serve (default: .)
  -p    Localhost port (default: 8080)
  -h    Show this help message

Examples:
  # Serve current directory on port 8080
  n2_mdview

  # Serve a specific folder on default port 8080
  n2_mdview -d ~/notes
  n2_mdview ~/notes

  # Serve a specific folder on a custom port
  n2_mdview -d ~/notes -p 9000

  # Show help
  n2_mdview -h
EOF
    }

    while getopts ":d:p:h-:" opt; do
        case "${opt}" in
            d)
                dir="${OPTARG}"
                ;;
            p)
                port="${OPTARG}"
                ;;
            h)
                _n2_mdview_help
                return 0
                ;;
            -)
                case "${OPTARG}" in
                    help)
                        _n2_mdview_help
                        return 0
                        ;;
                    *)
                        echo "n2_mdview: invalid option -- '--${OPTARG}'" >&2
                        return 1
                        ;;
                esac
                ;;
            \?)
                echo "n2_mdview: invalid option -- '-${OPTARG}'" >&2
                echo "Try 'n2_mdview -h' for more information." >&2
                return 1
                ;;
            :)
                echo "n2_mdview: option '-${OPTARG}' requires an argument." >&2
                return 1
                ;;
        esac
    done
    shift $((OPTIND - 1))

    # Allow passing directory as a positional argument (e.g., n2_mdview /path/to/notes)
    if [[ $# -gt 0 ]]; then
        dir="$1"
    fi

    python3 "${script_path}" -d "${dir}" -p "${port}" -a "${assets_path}"
}
