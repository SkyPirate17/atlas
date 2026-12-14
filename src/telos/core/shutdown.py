import datetime as dt
import pandas as pd

FUEL_DENSITY = 6.0 # pounds per gal

def create_shutdown_df(airplane_dict: dict, mission_dict: dict) -> pd.DataFrame:

    header = {
        "Name": "none",
        "Maximum BHP": "bhp",
        "Maximum RPM": "rpm",
        "Minimum RPM": "rpm",
        "BSFC": "lb/hp-hr",
        "ETE": "hh:mm",
        "%BHP" : "percent",
        "BHP": "bhp",
        "PPH": "pph",
        "FF": "gph",
        "GS": "knots",
        "Time": "hh:mm",
        "Fuel": "gal",
        "Dist": "nmi",
    }
    
    rows = [header]

    # Parse ETE to timedelta
    ete_raw = mission_dict["shutdown"]["ete"]
    hh, mm = ete_raw.split(":")
    ete = dt.timedelta(hours=int(hh), minutes=int(mm))

    # Gather inputs
    name = airplane_dict["name"]
    maximum_bhp = airplane_dict["maximum_bhp"]["value"]
    maximum_rpm = airplane_dict["maximum_rpm"]["value"]
    minimum_rpm = airplane_dict["minimum_rpm"]["value"]
    bsfc = airplane_dict["bsfc"]["value"]

    # Intermediate
    percent_bhp = minimum_rpm / maximum_rpm
    bhp = maximum_bhp * percent_bhp
    pph = bsfc * bhp
    ff = pph / FUEL_DENSITY
    gs = 0

    # Output
    time = str(ete).rsplit(':', 1)[0]
    fuel = (ete.total_seconds() / 3600) * ff
    dist = (ete.total_seconds() / 3600) * gs

    # Organize the data
    data = {
        "Name": name,
        "Maximum BHP": maximum_bhp,
        "Maximum RPM": maximum_rpm,
        "Minimum RPM": minimum_rpm,
        "BSFC": bsfc,
        "ETE": ete_raw,
        "%BHP": round(percent_bhp*100, 0),
        "BHP": round(bhp, 0),
        "PPH": round(pph, 1),
        "FF": round(ff, 1),
        "GS": round(gs, 0),
        "Time": time,
        "Fuel": round(fuel, 1),
        "Dist": round(dist, 1),
    }

    # Append data to list of rows
    rows.append(data)

    # Create dataframe
    df = pd.DataFrame(rows, columns=header.keys())

    return df