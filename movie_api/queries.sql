-- All of the queries requested by The Movies DB

SELECT m.title, g.genre_name 
FROM movie m
JOIN movie_genres mg
ON m.id = mg.movie_id
JOIN genre g ON mg.genre_id = g.id
ORDER BY m.title;

SELECT c.country_name, COUNT(m.id) AS movie_count
FROM country c
LEFT JOIN movie m ON c.id = m.country_id
GROUP BY c.country_name
ORDER BY movie_count DESC;

SELECT m.title, l.language_name AS language_spoken
FROM movie m
JOIN language l
ON m.language_id = l.id
ORDER BY language_spoken;

SELECT title, budget
FROM movie
WHERE budget > 50000000
ORDER BY budget DESC;

SELECT movie_status, AVG(score) AS average_score
FROM movie
GROUP BY movie_status;

SELECT 
c.country_name AS country,
MAX(m.revenue) AS max_revenue_generated
FROM country c
JOIN movie m
ON c.id = m.country_id
GROUP BY c.country_name
ORDER BY max_revenue_generated DESC;


SELECT g.genre_name, 
AVG(m.score) AS average_score,
COUNT (m.id) AS movie_count
FROM genre g
JOIN movie_genres mg 
ON g.id = mg.genre_id
JOIN movie m 
ON mg.movie_id = m.id
GROUP BY g.genre_name
HAVING
COUNT(m.id) >= 5
ORDER BY 
average_score DESC;

SELECT title,
release_date,
score,
revenue
FROM movie
WHERE release_date >= CURRENT_DATE - INTERVAL '3 years'
AND score > 80
ORDER BY 
score DESC, release_date DESC;

SELECT l.language_name, SUM(m.revenue) AS total_revenue,
COUNT(m.id) AS movie_count
FROM language l
JOIN movie m 
ON l.id = m.language_id
GROUP BY
l.language_name
ORDER BY 
total_revenue DESC;
