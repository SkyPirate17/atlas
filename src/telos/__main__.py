from telos import cli, gui

import sys

if __name__ == "__main__":

    if not sys.argv[1:]:
        gui.main()
    else:
        cli.main()