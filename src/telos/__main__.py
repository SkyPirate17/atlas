from telos import cli
from telos.gui import app

import sys

if __name__ == "__main__":

    if not sys.argv[1:]:
        app.main()
    else:
        cli.main()