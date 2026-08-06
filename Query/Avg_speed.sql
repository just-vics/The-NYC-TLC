/*
    Task: Finding the find the Top Pickup Zones with the Highest Average Speed (MPH).

        Objective:
        This analysis is designed to pinpoint the NYC taxi pickup zones where vehicles move the fastest on average. It 
        combines total visits with the average allowing the comapny to see which Zones facilitate high-speed trips. 

        Business Value:
        The insights can guide:
            -Drivers to decide where to position themselves during. If certain zones consistently
             have higher average speeds, drivers can head there to 
             complete trips faster, potentially earning more money per hour by serving more passengers.

            -The company to better allocate their vehicles. By directing more cars 
             to faster-moving zones, they can reduce idle time, lower fuel costs, and 
             serve more customers with the same number of vehicles.
*/

WITH speed AS(
    SELECT 
        PULocationID,
        total_amount,
        tpep_pickup_datetime,
        tpep_dropoff_datetime,
        trip_distance,

        (trip_distance / (EXTRACT(EPOCH FROM (tpep_dropoff_datetime - tpep_pickup_datetime)) / 3600.0)) AS mph
    From 
        trips
    WHERE
        trip_distance > 1
        AND total_amount > 10
        AND tpep_dropoff_datetime > tpep_pickup_datetime
        AND EXTRACT(EPOCH FROM (tpep_dropoff_datetime - tpep_pickup_datetime)) > 60
        AND NOT (
            EXTRACT(HOUR FROM tpep_pickup_datetime) BETWEEN 0 AND 6)
            
)
SELECT 
    tzl.Zone AS Pickup_Zones,
    COUNT(*) AS Number_of_Trips,  
    ROUND(AVG(ts.mph),1) AS Avg_Speed_Mph
FROM speed AS ts
JOIN zones AS  tzl ON ts.PULocationID = tzl.LocationID
GROUP BY tzl.Zone
HAVING COUNT(*) > 5 
ORDER BY avg_speed_mph DESC