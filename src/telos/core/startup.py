import datetime as dt
import pandas as pd

FUEL_DENSITY = 6.0 # pounds per gal

def startup(name: str, ete: dt.timedelta, bhp: float, bsfc: float) -> pd.DataFrame:

    header = {
        "Name": "none",
        "ETE": "hh:mm",
        "BHP": "bhp",
        "BSFC": "lb/hp-hr",
        "FF": "gph",
        "GS": "knots",
        "Time": "hh:mm",
        "Fuel": "gal",
        "Dist": "nmi",
    }

    rows = [header]

    # Intermediate
    ff = bsfc * bhp / FUEL_DENSITY
    gs = 0

    # Output
    time = str(ete).rsplit(':', 1)[0]
    fuel = (ete.total_seconds() / 3600) * ff
    dist = (ete.total_seconds() / 3600) * gs

    # Organize the data
    data = {
        "Name": name,
        "ETE": time,
        "BHP": round(bhp, 0),
        "BSFC": round(bsfc, 2),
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
