--A. Top 10 Movies by Average Rating
SELECT
    m.movie_id,
    m.title,
    COUNT(f.rating) AS num_ratings,
    ROUND(AVG(f.rating), 2) AS avg_rating
FROM fact.fact_ratings f
JOIN dim.dim_movie m ON f.movie_id = m.movie_id
GROUP BY m.movie_id, m.title
HAVING COUNT(f.rating) >= 100
ORDER BY avg_rating DESC
LIMIT 10;

--B. Least 10 Movies by Average Rating
SELECT
    m.movie_id,
    m.title,
    COUNT(f.rating) AS num_ratings,
    ROUND(AVG(f.rating), 2) AS avg_rating
FROM fact.fact_ratings f
JOIN dim.dim_movie m ON f.movie_id = m.movie_id
GROUP BY m.movie_id, m.title
HAVING COUNT(f.rating) >= 100
ORDER BY avg_rating ASC
LIMIT 10;

--C. Top 5 Genres by Number of Ratings
SELECT
    genre,
    COUNT(*) AS total_ratings
FROM fact.fact_ratings f
JOIN dim.dim_movie m ON f.movie_id = m.movie_id
CROSS JOIN LATERAL unnest(string_to_array(m.genres, '|')) AS genre
GROUP BY genre
ORDER BY total_ratings DESC
LIMIT 5;

--D. Least 5 Genres by Number of Ratings
SELECT
    genre,
    COUNT(*) AS total_ratings
FROM fact.fact_ratings f
JOIN dim.dim_movie m ON f.movie_id = m.movie_id
CROSS JOIN LATERAL unnest(string_to_array(m.genres, '|')) AS genre
GROUP BY genre
ORDER BY total_ratings ASC
LIMIT 5;

