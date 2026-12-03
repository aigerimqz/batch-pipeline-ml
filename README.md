# Practical Task 7: Batch Prediction Pipeline  

Author: Aigerim Manat

Predicts the food group from 10 nutrition values per 100 g using a Random Forest model.

Flow: input_data -> batch_predict.py -> predictions (every 5 minutes).

The input data is a sample of 100 foods from foods.csv. The model may have seen
some of them in training, so this demo does not measure accuracy.

## How to run

    pip install -r requirements.txt
    python init_db.py
    python scheduler.py