import telos

import argparse
from pathlib import Path
from telos import process

def main():

    # Command line arguments.
    parser = argparse.ArgumentParser(description=f"{telos.__title__} {telos.__version__}", formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    
    # parser.add_argument("-i", "--input", type=Path, required=True, help="specifies the input file")
    # parser.add_argument("-o", "--output", type=Path, required=True, help="specifies the output Excel workbook (.xlsx)")
    # parser.add_argument("--case", type=Path, required=True, help="specifies the input case file (.toml)")
    parser.add_argument("--debug", action="store_true", help="enable debug mode")

    args = parser.parse_args()

    # Call the processor.
    process.main(args)