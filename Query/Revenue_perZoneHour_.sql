/*
    Task: Finding the Total Revenue per every hour per Pickup Borough .

        Objective:
        This analysis is designed to calculate the revenue genereted by each borough for every hour of the day
        It combines the pickup hour withthe revenue made during that specific hour, 
        allowing the company to see exactly how much profit (revenue) each borough brings in at different times.

        Business Value:
        The insights can guide:
            -The company to direct more drivers to high-revenue 
            areas during peak times, maximizing the total earnings per shift.

            -Managers to schedule more vehicles or drivers in specific boroughs. 
*/

WITH filtered_trips AS(
    
    SELECT 
        PULocationID,
        total_amount,
        EXTRACT(HOUR FROM tpep_pickup_datetime) AS Pickup_Hour
    From 
        trips
    WHERE
        trip_distance > 1
        AND total_amount > 10
        AND tpep_dropoff_datetime > tpep_pickup_datetime
        AND EXTRACT(EPOCH FROM (tpep_dropoff_datetime - tpep_pickup_datetime)) > 60         
)

SELECT
    tzl.Borough AS Pickup_Borough,
    ft.Pickup_Hour,
    Round(SUM(ft.total_amount),2) AS Total_Revenue
FROM filtered_trips AS ft
INNER JOIN zones AS  tzl ON ft.PULocationID = tzl.LocationID
GROUP BY
    tzl.Borough,
    ft.Pickup_Hour
ORDER BY
    Pickup_Borough, 
    Pickup_Hour;

    