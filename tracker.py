import sqlite3
import pandas as pd

DB_NAME = "logistics.db"


def setup_database(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS shipments (
            shipment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            route TEXT NOT NULL,
            carrier TEXT NOT NULL,
            planned_days INTEGER NOT NULL,
            actual_days INTEGER NOT NULL,
            delay_reason TEXT)""")

    cursor.execute("SELECT COUNT(*) FROM shipments")
    if cursor.fetchone()[0] == 0:
        sample_data = [
            ("Bishkek - Almaty", "TransAsia", 2, 2, None),
            ("Bishkek - Almaty", "TransAsia", 2, 4, "Border queue"),
            ("Kashgar - Bishkek", "SilkRoad Cargo", 5, 7, "Customs clearance"),
            ("Kashgar - Bishkek", "SilkRoad Cargo", 5, 5, None),
            ("Almaty - Tashkent", "SteppeExpress", 4, 6, "Weather"),
            ("Bishkek - Tashkent", "TransAsia", 3, 3, None),
            ("Kashgar - Bishkek", "SteppeExpress", 5, 8, "Border queue"),
            ("Almaty - Tashkent", "SilkRoad Cargo", 4, 5, "Documentation"),]
        cursor.executemany("""
            INSERT INTO shipments (route, carrier, planned_days, actual_days, delay_reason)
            VALUES (?, ?, ?, ?, ?)
        """, sample_data)
        conn.commit()


def analyze_delays(conn):
    df = pd.read_sql_query("SELECT * FROM shipments", conn)
    df["delay_days"] = df["actual_days"] - df["planned_days"]
    df["status"] = df["delay_days"].apply(lambda d: "Delayed" if d > 0 else "On Time")

    print("=== Shipment Summary ===")
    print(df[["shipment_id", "route", "carrier", "delay_days", "status"]])

    print("\n=== Average Delay by Route (days) ===")
    route_summary = (
        df.groupby("route")["delay_days"]
        .agg(["count", "mean", "max"])
        .round(2)
        .sort_values(by="mean", ascending=False))
    print(route_summary)

    print("\n=== Top Delay Reasons ===")
    reasons = df["delay_reason"].fillna("No delay").value_counts()
    print(reasons)


if __name__ == "__main__":
    with sqlite3.connect(DB_NAME) as conn:
        setup_database(conn)
        analyze_delays(conn)
