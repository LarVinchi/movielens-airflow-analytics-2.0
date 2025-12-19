CREATE TABLE IF NOT EXISTS staging.movies (
    movie_id INTEGER,
    title TEXT,
    genres TEXT
);

CREATE TABLE IF NOT EXISTS staging.ratings (
    user_id INTEGER,
    movie_id INTEGER,
    rating FLOAT,
    rating_timestamp TIMESTAMP
);