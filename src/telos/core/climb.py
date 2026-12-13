import math
import datetime as dt
import pandas as pd

FUEL_DENSITY = 6.0 # pounds per gallon

def create_climb_df(airplane_dict: dict, mission_dict: dict, gross_weight: float) -> pd.DataFrame:

    header = {
        "Name": "none",
        "h_0": "ft",
        "h_1": "ft",
        "Maximum BHP": "bhp",
        "BSFC": "lb/hp-hr",
        "ROC_0": "ft/min",
        "ROC_1": "ft/min",
        "t_0": "min",
        "t_1": "min",
        "ETE": "hh:mm",
        "%BHP": "percent",
        "BHP": "bhp",
        "PPH": "pph",
        "FF": "gph",
        "CAS": "knots",
        "TAS": "knots",
        "GS": "knots",
        "Time": "hh:mm",
        "Fuel": "gal",
        "Dist": "nmi",
    }

    rows = [header]

    # Gather inputs
    name = airplane_dict["name"]
    maximum_bhp = airplane_dict["maximum_bhp"]["value"]
    bsfc = airplane_dict["bsfc"]["value"]
    cas = airplane_dict["vy"]["value"]
    b0 = airplane_dict["rate_of_climb"]["coefficients"]["constant"]
    b1 = airplane_dict["rate_of_climb"]["coefficients"]["gross_weight"]
    b2 = airplane_dict["rate_of_climb"]["coefficients"]["density_altitude"]
    x0 = 1.0
    x1 = gross_weight
    h_0 = mission_dict["takeoff"]["true_altitude"]["value"]
    h_1 = mission_dict["cruise"]["true_altitude"]["value"]
    h = (h_0, h_1)

    # Intermediate

    # Compute ROC at each altitude
    roc = {x2: b0*x0 + b1*x1 + b2*x2 for x2 in h}

    # Compute time to climb at each altitude
    t = {x2: (1/b2)*math.log(roc / (b0 + b1*x1)) for x2, roc in roc.items()}

    # Compute elapsed time between first and second altitude
    minutes = t[h_1] - t[h_0]
    ete = dt.timedelta(minutes=minutes)

    # Compute fuel flow and ground speed
    percent_bhp = 1.0
    bhp = maximum_bhp * percent_bhp
    pph = bhp * bsfc
    ff = pph / FUEL_DENSITY
    tas = cas # this is a horrible horrible very bad assumption
    gs = tas

    # Output
    time = str(ete).rsplit(':', 1)[0]
    fuel = (ete.total_seconds() / 3600) * ff
    dist = (ete.total_seconds() / 3600) * gs

    # Organize the data
    data = {
        "Name": name,
        "h_0": h_0,
        "h_1": h_1,
        "Maximum BHP": maximum_bhp,
        "BSFC": bsfc,
        "ROC_0": round(roc[h_0], 0),
        "ROC_1": round(roc[h_1], 0),
        "t_0": round(t[h_0], 1),
        "t_1": round(t[h_1], 1),
        "ETE": time,
        "%BHP": percent_bhp,
        "BHP": bhp,
        "PPH": pph,
        "FF": ff,
        "CAS": cas,
        "TAS": tas,
        "GS": gs,
        "Time": time,
        "Fuel": round(fuel, 1),
        "Dist": round(dist, 1),
    }

    rows.append(data)

    df = pd.DataFrame(rows, columns=header.keys())

    return df