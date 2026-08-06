/*
    Task: Aggregating the taxi data to get Total Daily Revenue for all of January 2023 to Predict Febuary.

        Objective:
        This analysis is designed to calculate the revenue genereted by each borough per day for January
        With the information obtained, allows to predict the revenue for February 

*/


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


