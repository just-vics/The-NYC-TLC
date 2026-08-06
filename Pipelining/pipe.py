import duckdb
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


"""
    This pipeline extracts daily taxi revenue data from January 2023, builds
    a separate Linear Regression model , and displays the daily revenue for 
    February 2023.
"""

def extract_daily_revenue():

    """Stage 1: Get daily revenue per borough from DuckDB."""
    con = duckdb.connect(r"TAXI_BASE")
    query = """
     WITH filtered_trips AS(
    SELECT 
        PULocationID,
        tpep_pickup_datetime,
        total_amount,
        EXTRACT(HOUR FROM tpep_pickup_datetime) AS Pickup_Hour
    From 
        trips
    WHERE
        trip_distance > 1
        AND total_amount > 10
        AND DATE_TRUNC('month', tpep_pickup_datetime) = DATE '2023-01-01'
        AND NOT (
            EXTRACT(HOUR FROM tpep_pickup_datetime) BETWEEN 0 AND 6)  
        AND tpep_dropoff_datetime > tpep_pickup_datetime
        AND EXTRACT(EPOCH FROM (tpep_dropoff_datetime - tpep_pickup_datetime)) > 60         
)

SELECT
    tzl.Borough AS Pickup_Borough,
    CAST(ft.tpep_pickup_datetime AS DATE) AS Trip_Date,
    Round(SUM(ft.total_amount),2) AS Total_Revenue
FROM filtered_trips AS ft
INNER JOIN zones AS  tzl ON ft.PULocationID = tzl.LocationID
GROUP BY
    tzl.Borough,
    Trip_Date
ORDER BY
    Pickup_Borough,
    Trip_Date;
  """
    df = con.execute(query).fetchdf()

    return df

def build_model(borough_df):

    borough_df = borough_df.reset_index(drop=True)
    borough_df["day_num"] = range(1, len(borough_df) + 1)
    X = borough_df[["day_num"]]
    y = borough_df["Total_Revenue"]
    model = LinearRegression()
    model.fit(X, y)

    return model

def predict_february(model, start_day=32, num_days=28):
    future_days = np.array([[day] for day in range(start_day, start_day + num_days)])
    predictions = model.predict(future_days)
    
    return pd.DataFrame({
        "Feb_Day": range(1, num_days + 1),
        "Predicted_Revenue": predictions.round(2)
    })

def run_pipeline():
    df = extract_daily_revenue()

    all_forecasts = []
    for borough in df["Pickup_Borough"].unique():
        borough_df = df[df["Pickup_Borough"] == borough]
        model = build_model(borough_df)
        forecast = predict_february(model)
        forecast["Pickup_Borough"] = borough
        all_forecasts.append(forecast)

    final_forecast = pd.concat(all_forecasts, ignore_index=True)
    final_forecast.to_csv(r"CSV\feb_forecast.csv", index=False)
    df.to_csv(r"CSV\jan_actual.csv", index=False)
    print("Pipeline complete. Files saved.")

if __name__ == "__main__":
    run_pipeline()