import sqlite3
from datetime import datetime

import joblib
import pandas as pd

FEATURES = ["calories", "protein", "fat", "carbs", "sugar",
            "fiber", "sodium", "sat_fat", "cholesterol", "water"]


def run_batch():
    # connect to the database
    con = sqlite3.connect("batch.db")

    # read only the rows that have no prediction yet
    data = pd.read_sql(
        "SELECT * FROM input_data WHERE id NOT IN (SELECT id FROM predictions) LIMIT 20",
        con,
    )

    if data.empty:
        print("No new rows")
        con.close()
        return

    # load the model and predict
    model = joblib.load("model.joblib")
    predictions = model.predict(data[FEATURES])

    # save the results
    now = datetime.now().isoformat(sep=" ", timespec="seconds")
    for row_id, pred in zip(data["id"], predictions):
        con.execute(
            "INSERT INTO predictions (id, prediction, prediction_timestamp) VALUES (?, ?, ?)",
            (int(row_id), str(pred), now),
        )

    con.commit()
    con.close()
    print(now, "Saved", len(data), "predictions")


if __name__ == "__main__":
    run_batch()