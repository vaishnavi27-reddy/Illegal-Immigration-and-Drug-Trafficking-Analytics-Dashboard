-- Total Cases
SELECT COUNT(*) AS Total_Cases
FROM incidents;

-- Incident Type Distribution
SELECT Incident_Type, COUNT(*) AS Total_Cases
FROM incidents
GROUP BY Incident_Type;

-- District-wise Cases
SELECT District, COUNT(*) AS Total_Cases
FROM incidents
GROUP BY District
ORDER BY Total_Cases DESC;

-- Status Distribution
SELECT Status, COUNT(*) AS Total_Cases
FROM incidents
GROUP BY Status;

-- Average People Involved
SELECT AVG(People_Involved) AS Avg_People
FROM incidents;