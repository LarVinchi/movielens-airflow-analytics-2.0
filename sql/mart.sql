CREATE TABLE IF NOT EXISTS mart.dim_movie (
    movie_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genres TEXT,
    release_year INTEGER
);

CREATE TABLE IF NOT EXISTS mart.dim_date (
    date_key DATE PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    month_start DATE
);

CREATE TABLE IF NOT EXISTS mart.fact_ratings (
    rating_id INTEGER PRIMARY KEY,
    movie_id INTEGER REFERENCES mart.dim_movie(movie_id),
    rating NUMERIC(2,1),
    rating_time TIMESTAMP,
    date_key DATE REFERENCES mart.dim_date(date_key)
);
