import telos

import argparse
import traceback
import pandas as pd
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

    try:

        df_dict = process.main(args)

    except Exception as e:

        # Print the exception
        print(f"An unexpected error occurred: {e}\n")

        # Print the traceback when in debug mode
        if args.debug:
            traceback.print_exc()
            print()
            
    else:
        with pd.ExcelWriter(args.output, engine="openpyxl") as writer:
            for key, df in df_dict.items():
                df.to_excel(writer, sheet_name=key, index=False)

    finally:
        print("Complete!")