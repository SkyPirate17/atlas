from telos import *
from telos.core import process

import argparse
import traceback
import pandas as pd
from pathlib import Path

def main():

    print(f"{__title__} {__version__}")

    # Setup CLI argument parser
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    
    # parser.add_argument("-i", "--input", type=Path, required=False, help="specifies the input file")
    # parser.add_argument("-o", "--output", type=Path, required=False, help="specifies the output Excel workbook (.xlsx)")
    parser.add_argument("--debug", action="store_true", help="enable debug mode")

    # Parse CLI arguments
    args = parser.parse_args()

    # Map the arguments to variables
    input_path = r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\missions\kiyk-kchd.toml"
    output_path = r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\output\test.xlsx"
    debug = args.debug

    try:

        # Run the processor
        process.main(input_path, output_path, debug)

    except Exception as e:

        # Print the exception
        print(f"An unexpected error occurred: {e}\n")

        # Print the traceback when in debug mode
        if debug:
            traceback.print_exc()

    finally:

        # 
        print("Complete!")