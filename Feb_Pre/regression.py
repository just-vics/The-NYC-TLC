import duckdb
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

"""
    This script trains a Linear Regression model on January 2023 taxi revenue data 
    to predict daily revenue for February 2023. 
"""

con = duckdb.connect("/TAXI_BASE")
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
INNER JOIN zones AS tzl ON ft.PULocationID = tzl.LocationID
GROUP BY
    tzl.Borough,
    Trip_Date
ORDER BY
    Pickup_Borough,
    Trip_Date;
    """
df=con.execute(query).fetchdf()

df["day_num"] = range(1, len(df) + 1)

bronx_df = df[df["Pickup_Borough"] == "Bronx"].reset_index(drop=True)
bronx_df["day_num"] = range(1, len(bronx_df) + 1)

X = bronx_df[["day_num"]]
y = bronx_df["Total_Revenue"]

model = LinearRegression()
model.fit(X, y)

future_days=np.array([[day] for day in range(32,60)])
predictions=model.predict(future_days)

feb_prediction = pd.DataFrame({
    "Feb_Day": range(1, 29),
    "Predicted_Revenue": predictions.round(2)
})

print(feb_prediction)




