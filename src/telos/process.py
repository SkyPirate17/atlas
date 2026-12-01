from telos.performance import startup, climb, cruise, loiter, reserve, shutdown

def summary():
    return None

def main(args):

    args.output = r"D:\Users\jgros\Documents\GitHub\atlas\src\telos\data\output\test.xlsx"

    df_startup = startup(args)
    df_climb = climb(args)
    df_cruise = cruise(args)
    df_loiter = loiter(args)
    df_reserve = reserve(args)
    df_shutdown = shutdown(args)

    df_dict = {
        "Startup, Taxi, Run-Up": df_startup,
        "Climb": df_climb,
        "Cruise": df_cruise,
        "Loiter": df_loiter,
        "Reserve": df_reserve,
        "Taxi, Shutdown": df_shutdown,
    }

    return df_dict