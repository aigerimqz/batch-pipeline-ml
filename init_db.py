import sqlite3
import pandas as pd

FEATURES = ["calories", "protein", "fat", "carbs", "sugar",
            "fiber", "sodium", "sat_fat", "cholesterol", "water"]

con = sqlite3.connect("batch.db")

# table for input data
columns = ", ".join(f"{f} REAL" for f in FEATURES)
con.execute(f"CREATE TABLE IF NOT EXISTS input_data (id INTEGER PRIMARY KEY, {columns})")

# table for predictions
con.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY,
    prediction TEXT,
    prediction_timestamp TEXT
)
""")

# load from foods.csv
data = pd.read_csv("foods.csv")[FEATURES].sample(100, random_state=42)
data.to_sql("input_data", con, if_exists="append", index=False)

con.commit()
con.close()
print("Done")