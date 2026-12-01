import telos

import argparse
import traceback
import pandas as pd
from pathlib import Path
from telos import process

def main():

    # Setup CLI argument parser
    parser = argparse.ArgumentParser(description=f"{telos.__title__} {telos.__version__}", formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    
    parser.add_argument("-i", "--input", type=Path, required=False, help="specifies the input file")
    parser.add_argument("-o", "--output", type=Path, required=False, help="specifies the output Excel workbook (.xlsx)")
    parser.add_argument("--debug", action="store_true", help="enable debug mode")

    # Parse CLI arguments
    args = parser.parse_args()

    # Exception handler
    try:

        # Run the processor
        df_dict = process.main(args)

    except Exception as e:

        # Print the exception
        print(f"An unexpected error occurred: {e}\n")

        # Print the traceback when in debug mode
        if args.debug:
            traceback.print_exc()
            print()
            
    else:

        # Export the dataframe dictionary
        with pd.ExcelWriter(args.output, engine="openpyxl") as writer:
            for key, df in df_dict.items():
                df.to_excel(writer, sheet_name=key, index=False)

    finally:
        print("Complete!")