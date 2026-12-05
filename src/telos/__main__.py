import sys

from telos import cli, gui

if __name__ == "__main__":

    if not sys.argv[1:]:
        gui.main()
    else:
        cli.main()