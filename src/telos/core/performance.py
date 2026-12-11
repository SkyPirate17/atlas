import datetime as dt
import pandas as pd

import numpy as np
from dataclasses import dataclass

FUEL_DENSITY = 6.0 # pounds per gallon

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

def climb(name: str, h: tuple, bhp: float, bsfc: float, cas: float):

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

    # Intermediate
    roc = [600, 300]
    t = [0, 0.5]
    # roc = [b0 + b1*x1 + b2*x2 for altitude in h]
    # t = [(1/b2)*ln(roc)/(b0 + b1*x1) for altitude in h]

    ete = t[1] - t[0]

    ff = bhp * bsfc / FUEL_DENSITY
    tas = cas
    gs = tas

    # Output
    time = ete
    fuel = ete * ff
    dist = ete * gs

    # Organize the data
    data = {
        "Name": name,
        "h_0": h[0],
        "h_1": h[1],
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

# def cruise(args: argparse.Namespace):

#     df = pd.DataFrame()

#     return df

# def loiter(args: argparse.Namespace):

#     df = pd.DataFrame()

#     return df

# def reserve(args: argparse.Namespace):

#     df = pd.DataFrame()

#     return df

# def shutdown(args: argparse.Namespace):

#     df = pd.DataFrame()

#     return df

@dataclass
class Performance:
    
    model: str
    coefficients: dict

    def evalute(self, x):

        model = self.model

        # Map regressors
        x = np.array(self.x)

        # Map the regression coefficients
        b = np.array(self.coefficients)

        # Map the error term
        err = 0.0

        # Solve for the regressand
        y = x*b.T + err

        # 
        match model:
            case "linear":
                y = y
            case "log-linear":
                y = 10^y
            case _:
                raise ValueError("Model is undefined.")

        return y