SELECT COUNT(*) AS stores FROM dark_stores;
-- Result:13
SELECT COUNT(*) AS hour_bands FROM hour_bands;
-- Result:17
SELECT COUNT(*) AS orders FROM orders;
-- Result:6000
SELECT status, COUNT(*) AS n FROM orders GROUP BY status;
-- Result:Cancelled 384, Delivered 5616