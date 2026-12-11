from telos.core.performance import startup, climb #, cruise, loiter, reserve, shutdown

import tomllib
import datetime as dt
import pandas as pd
from pathlib import Path
from openpyxl.styles import Alignment

def summary():
    return None

def main(input_path, output_path, debug):

    case = {
        "airplanes": [
            Path(r"D:\Users\jgros\Documents\Github\atlas\src\telos\data\airplanes\c150m.toml"),
            Path(r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\airplanes\c152.toml"), 
            Path(r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\airplanes\aa5a.toml"),
            Path(r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\airplanes\aa5b.toml"),
        ]
    }

    df_dict = {
        "Startup, Taxi, Run-Up": [],
        # "Climb": [],
        # "Cruise": [],
        # "Loiter": [],
        # "Reserve": [],
        # "Taxi, Shutdown": [],
    }

    with open(input_path, "rb") as f:
        mission = tomllib.load(f)

    for i in case["airplanes"]:

        with open(i, "rb") as f:
            airplane = tomllib.load(f)

        # Get basic info
        name = airplane["name"]
        icao = airplane["icao"]
        seats = airplane["seats"]
        engine = airplane["engine"]

        # Statup, taxi, run-up
        ete = mission["startup"]["ete"]
        hh, mm = ete.split(":")
        ete = dt.timedelta(hours=int(hh), minutes=int(mm))

        maximum_bhp = airplane["maximum_bhp"]["value"]
        maximum_rpm = airplane["maximum_rpm"]["value"]
        minimum_rpm = airplane["minimum_rpm"]["value"]
        bsfc = airplane["bsfc"]["value"]

        bhp = maximum_bhp * (minimum_rpm / maximum_rpm)

        df_startup = startup(name, ete, bhp, bsfc)

        df_dict["Startup, Taxi, Run-Up"].append(df_startup)
        # "Climb": df_climb,
        # "Cruise": df_cruise,
        # "Loiter": df_loiter,
        # "Reserve": df_reserve,
        # "Taxi, Shutdown": df_shutdown,

    for key, df_list in df_dict.items():
        df = pd.concat(df_list, ignore_index=True)
        df = df.drop_duplicates()

        df_dict[key] = df

    # Export the dataframe dictionary
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for key, df in df_dict.items():
            df.to_excel(writer, sheet_name=key, index=False)

            # Center-align every column except the first
            worksheet = writer.sheets[key]

            for col in worksheet.iter_cols(min_col=2):
                for cell in col:
                    cell.alignment = Alignment(horizontal="center")