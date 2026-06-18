-- Task 2: SQL Querying

-- 1. Combine users, songs, and song_plays using JOINs
SELECT 
    sp.play_id,
    u.name AS user_name,
    u.email AS user_email,
    s.title AS song_title,
    s.artist,
    sp.play_timestamp
FROM song_plays sp
JOIN users u ON sp.user_id = u.user_id
JOIN songs s ON sp.song_id = s.song_id
ORDER BY sp.play_timestamp DESC;

-- 2. Aggregations
-- Total plays per song
SELECT 
    s.title,
    s.artist,
    COUNT(sp.play_id) AS total_plays
FROM songs s
LEFT JOIN song_plays sp ON s.song_id = sp.song_id
GROUP BY s.song_id, s.title, s.artist
ORDER BY total_plays DESC;

-- Total plays per user
SELECT 
    u.name AS user_name,
    COUNT(sp.play_id) AS total_plays
FROM users u
LEFT JOIN song_plays sp ON u.user_id = sp.user_id
GROUP BY u.user_id, u.name
ORDER BY total_plays DESC;

-- Top 10 most-played songs
SELECT 
    s.title,
    s.artist,
    COUNT(sp.play_id) AS total_plays
FROM songs s
JOIN song_plays sp ON s.song_id = sp.song_id
GROUP BY s.song_id, s.title, s.artist
ORDER BY total_plays DESC
LIMIT 10;

-- 3. Window function: Find each user's most recently played song
WITH RankedPlays AS (
    SELECT 
        u.name AS user_name,
        s.title AS song_title,
        s.artist,
        sp.play_timestamp,
        ROW_NUMBER() OVER(PARTITION BY u.user_id ORDER BY sp.play_timestamp DESC) as rn
    FROM users u
    JOIN song_plays sp ON u.user_id = sp.user_id
    JOIN songs s ON sp.song_id = s.song_id
)
SELECT 
    user_name,
    song_title,
    artist,
    play_timestamp AS last_played_at
FROM RankedPlays
WHERE rn = 1;
