CREATE TABLE IF NOT EXISTS core.movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genres TEXT,
    release_year INTEGER
);

CREATE TABLE IF NOT EXISTS core.ratings (
    rating_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    movie_id INTEGER NOT NULL,
    rating NUMERIC(2,1) NOT NULL CHECK (rating BETWEEN 0.5 AND 5.0),
    rating_time TIMESTAMP NOT NULL
);
