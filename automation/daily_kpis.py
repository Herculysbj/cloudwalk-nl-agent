import pandas as pd
from sqlalchemy import create_engine
from datetime import timedelta

engine = create_engine("sqlite:///db/database.db")

def compute_daily_kpis():
    df = pd.read_sql("SELECT * FROM transactions", engine)
    df["day"] = pd.to_datetime(df["day"])

    today = df["day"].max()

    def tpv(d):
        return df[df["day"] == d]["amount_transacted"].sum()

    report = {
        "today": tpv(today),
        "d-1": tpv(today - timedelta(days=1)),
        "d-7": tpv(today - timedelta(days=7)),
        "d-30": tpv(today - timedelta(days=30)),
    }

    return report