from .startup import create_startup_df
from .climb import create_climb_df
from .shutdown import create_shutdown_df
from .summary import create_summary_df
from .utils import to_namespace, concatenate_df_dict_by_key, export_df_dict_by_key

import tomllib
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
        "Summary": [],
        "Startup, Taxi, Run-Up": [],
        "Climb": [],
        # "Cruise": [],
        # "Loiter": [],
        # "Reserve": [],
        "Taxi, Shutdown": [],
    }

    with open(input_path, "rb") as f:
        mission_dict = tomllib.load(f)

    for i in case["airplanes"]:

        with open(i, "rb") as f:
            airplane_dict = tomllib.load(f)

        # Startup, Taxi, Run-Up
        df_startup = create_startup_df(airplane_dict=airplane_dict, mission_dict=mission_dict)
        df_dict["Startup, Taxi, Run-Up"].append(df_startup)

        # Climb
        df_climb = create_climb_df(airplane_dict=airplane_dict, mission_dict=mission_dict, gross_weight=1500)
        df_dict["Climb"].append(df_climb)

        # Cruise
        # df_cruise = create_cruise_df(airplane_dict=airplane_dict, mission_dict=mission_dict)
        # df_dict["Cruise"].append(df_cruise)

        # Loiter
        # "Loiter": df_loiter,

        # Reserve
        # "Reserve": df_reserve,

        # Taxi, Shutdown
        df_shutdown = create_shutdown_df(airplane_dict=airplane_dict, mission_dict=mission_dict)
        df_dict["Taxi, Shutdown"].append(df_shutdown)

        # Summary
        df_summary = create_summary_df(df_startup, df_climb, df_shutdown)
        df_dict["Summary"].append(df_summary)

    # Combine dataframes
    df_dict = concatenate_df_dict_by_key(df_dict=df_dict)

    # Export the dataframe dictionary
    export_df_dict_by_key(output_path=output_path, df_dict=df_dict)