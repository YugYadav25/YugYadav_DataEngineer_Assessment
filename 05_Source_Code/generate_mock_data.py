import csv
import random
from datetime import datetime, timedelta

def generate_mock_data():
    # Users
    users = [
        {"user_id": 1, "name": "Alice Smith", "email": "alice@example.com", "signup_date": "2023-01-15"},
        {"user_id": 2, "name": "Bob Jones", "email": "bob@example.com", "signup_date": "2023-02-20"},
        {"user_id": 3, "name": "Charlie Brown", "email": "charlie@example.com", "signup_date": "2023-03-05"},
        {"user_id": 4, "name": "Diana Prince", "email": "diana@example.com", "signup_date": "2023-04-10"},
        {"user_id": 5, "name": "Eve Davis", "email": "eve@example.com", "signup_date": "2023-05-25"},
        # Duplicate user to test cleaning
        {"user_id": 1, "name": "alice smith", "email": "alice@example.com", "signup_date": "2023-01-15"},
        # User with missing email to test cleaning
        {"user_id": 6, "name": "Frank White", "email": None, "signup_date": "2023-06-30"},
    ]

    with open('raw_users.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["user_id", "name", "email", "signup_date"])
        writer.writeheader()
        writer.writerows(users)

    # Songs
    songs = [
        {"song_id": 101, "title": "Shape of You", "artist": "Ed Sheeran", "duration_seconds": 233},
        {"song_id": 102, "title": "Blinding Lights", "artist": "The Weeknd", "duration_seconds": 200},
        {"song_id": 103, "title": "Dance Monkey", "artist": "Tones and I", "duration_seconds": 209},
        {"song_id": 104, "title": "Rockstar", "artist": "Post Malone", "duration_seconds": 218},
        {"song_id": 105, "title": "Someone You Loved", "artist": "Lewis Capaldi", "duration_seconds": 182},
        # Missing title to test cleaning
        {"song_id": 106, "title": None, "artist": "Unknown", "duration_seconds": 150},
    ]

    with open('raw_songs.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["song_id", "title", "artist", "duration_seconds"])
        writer.writeheader()
        writer.writerows(songs)

    # Song Plays
    plays = []
    play_id = 1
    start_date = datetime(2023, 10, 1)
    
    for _ in range(50):
        user_id = random.randint(1, 5)
        song_id = random.randint(101, 105)
        play_time = start_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23), minutes=random.randint(0, 59))
        plays.append({
            "play_id": play_id,
            "user_id": user_id,
            "song_id": song_id,
            "play_timestamp": play_time.strftime("%Y-%m-%d %H:%M:%S")
        })
        play_id += 1
        
    # Add a duplicate play
    if plays:
        duplicate_play = plays[0].copy()
        plays.append(duplicate_play)

    with open('raw_song_plays.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["play_id", "user_id", "song_id", "play_timestamp"])
        writer.writeheader()
        writer.writerows(plays)

if __name__ == "__main__":
    generate_mock_data()
    print("Mock raw CSV files generated: raw_users.csv, raw_songs.csv, raw_song_plays.csv")
