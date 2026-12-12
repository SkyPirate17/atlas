import pandas as pd
from dataclasses import dataclass
from openpyxl.styles import Alignment
from pathlib import Path
from types import SimpleNamespace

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

def to_namespace(d: dict):
    return SimpleNamespace(**{
        k: to_namespace(v) if isinstance(v, dict) else v
        for k, v in d.items()
    })

def concatenate_df_dict_by_key(df_dict: dict):

    '''
    
    Structure of input...
    
    df_dict = {
        key_1: [df_1a, df_1b ... df_1n], <- list of dataframes sharing the same header
        key_2: [df_2a, df_2b ... df_2n],
        key_3: [df_3a, df_3b ... df_3n],
        .
        .
        .
    }

    Structure of output...

    df_dict = {
        key_1: df_1, <- combined dataframe
        key_2: df_2,
        key_3: df_3,
        .
        .
        .    
    }
    
    '''

    for key, df_list in df_dict.items():
        df = pd.concat(df_list, ignore_index=True)
        df = df.drop_duplicates()

        df_dict[key] = df

    return df_dict

def export_df_dict_by_key(output_path: Path, df_dict: dict):

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            
            for key, df in df_dict.items():
                df.to_excel(writer, sheet_name=key, index=False)

                # Center-align every column except the first
                worksheet = writer.sheets[key]

                for col in worksheet.iter_cols(min_col=2):
                    for cell in col:
                        cell.alignment = Alignment(horizontal="center")

    return None