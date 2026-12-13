import datetime as dt
import pandas as pd

def create_summary_df(*args: pd.DataFrame):

    header = {
        "Name": "none",
        "Time": "hh:mm",
        "Fuel": "gal",
        "Dist": "nmi",
    }

    rows = [header]

    # Get the airplane name
    name = args[0]["Name"].iloc[1]

    # Columns to be summed
    cols = ["Time", "Fuel", "Dist"]

    # Concat data from all provided dataframes into a dictionary
    data = {col: pd.concat([df[col].iloc[1:] for df in args]).tolist() for col in cols}

    data["Time"] = [dt.timedelta(hours=int(t.split(":")[0]), minutes=int(t.split(":")[1])) for t in data["Time"]]

    for key, value in data.items():
        if type(value[0]) == dt.timedelta:

            data[key] = sum(value, dt.timedelta())
        else:
            data[key] = sum(value)

    time = str(data["Time"]).rsplit(':', 1)[0]
    fuel = round(data["Fuel"], 1)
    dist = round(data["Dist"], 1)

    data = {
        "Name": name,
        "Time": time,
        "Fuel": fuel,
        "Dist": dist,
    }

    rows.append(data)

    df = pd.DataFrame(rows, columns=header.keys())

    return df