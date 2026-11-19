USE weather_pipeline;

INSERT IGNORE INTO cities
(name, latitude, longitude)
VALUES
('Navi Mumbai', 19.0300, 73.0300),
('Delhi', 28.6100, 77.2200),
('Bengaluru', 12.9700, 77.5900),
('Chennai', 13.0800, 80.2700),
('Kolkata', 22.5700, 88.3600);

INSERT IGNORE INTO locations
(location_name, city, state, country, latitude, longitude, source)
SELECT
    name,
    name,
    CASE name
        WHEN 'Navi Mumbai' THEN 'Maharashtra'
        WHEN 'Delhi' THEN 'Delhi'
        WHEN 'Bengaluru' THEN 'Karnataka'
        WHEN 'Chennai' THEN 'Tamil Nadu'
        WHEN 'Kolkata' THEN 'West Bengal'
    END,
    'India',
    latitude,
    longitude,
    'scheduled_city'
FROM cities;

UPDATE cities c
JOIN locations l
    ON c.latitude = l.latitude
    AND c.longitude = l.longitude
SET c.location_id = l.id;