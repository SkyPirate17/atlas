from telos.core import *

from .performance import climb
from .startup import startup
from .utils import to_namespace, concatenate_df_dict_by_key, export_df_dict_by_key

import tomllib
import datetime as dt
import pandas as pd
from pathlib import Path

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
        mission = to_namespace(tomllib.load(f))

    for i in case["airplanes"]:

        with open(i, "rb") as f:
            airplane = to_namespace(tomllib.load(f))

        # Statup, taxi, run-up
        ete = mission.startup.ete
        hh, mm = ete.split(":")
        ete = dt.timedelta(hours=int(hh), minutes=int(mm))

        name = airplane.name
        bhp = airplane.maximum_bhp.value * (airplane.minimum_rpm.value / airplane.maximum_rpm.value)
        ete = ete
        bsfc = airplane.bsfc.value

        df_startup = startup(name=name, bhp=bhp, ete=ete, bsfc=bsfc)

        # Climb
        

        df_dict["Startup, Taxi, Run-Up"].append(df_startup)
        # "Climb": df_climb,
        # "Cruise": df_cruise,
        # "Loiter": df_loiter,
        # "Reserve": df_reserve,
        # "Taxi, Shutdown": df_shutdown,

    # Combine dataframes
    df_dict = concatenate_df_dict_by_key(df_dict=df_dict)

    # Export the dataframe dictionary
    export_df_dict_by_key(output_path=output_path, df_dict=df_dict)