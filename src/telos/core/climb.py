import pandas as pd

FUEL_DENSITY = 6.0 # pounds per gallon

def create_climb_df(airplane_dict: dict, mission_dict: dict) -> pd.DataFrame:

    header = {
        "Name": "none",
        "h_0": "ft",
        "h_1": "ft",
        "BHP": "bhp",
        "BSFC": "lb/hp-hr",
        "ROC_0": "ft/min",
        "ROC_1": "ft/min",
        "t_0": "hh:mm",
        "t_1": "hh:mm",
        "ETE": "hh:mm",
        "FF": "gph",
        "GS": "knots",
        "Time": "hh:mm",
        "Fuel": "gal",
        "Dist": "nmi",
    }

    rows = [header]

    name = airplane_dict["name"]
    maximum_bhp = airplane_dict["maximum_bhp"]["value"]
    bsfc = airplane_dict["bsfc"]["value"]
    cas = airplane_dict["vy"]["value"]
    h_0 = mission_dict["takeoff"]["true_altitude"]["value"]
    h_1 = mission_dict["cruise"]["true_altitude"]["value"]

    # Intermediate
    roc = [600, 300]
    t = [0, 0.5]
    # roc = [b0 + b1*x1 + b2*x2 for altitude in h]
    # t = [(1/b2)*ln(roc)/(b0 + b1*x1) for altitude in h]

    ete = t[1] - t[0]

    

    bhp = maximum_bhp
    pph = bhp * bsfc
    ff = pph / FUEL_DENSITY
    tas = cas
    gs = tas

    # Output
    time = ete
    fuel = ete * ff
    dist = ete * gs

    # Organize the data
    data = {
        "Name": name,
        "h_0": h_0,
        "h_1": h_1,
        "BHP": bhp,
        "BSFC": bsfc,
        "ROC_0": roc[0],
        "ROC_1": roc[1],
        "t_0": t[0],
        "t_1": t[1],
        "ETE": ete,
        "FF": ff,
        "GS": gs,
        "Time": time,
        "Fuel": fuel,
        "Dist": dist,
    }

    rows.append(data)

    df = pd.DataFrame(rows, columns=header.keys())

    return df
