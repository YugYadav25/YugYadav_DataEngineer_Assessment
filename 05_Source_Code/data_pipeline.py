import pandas as pd
from sqlalchemy import create_engine
import os

# Database configuration
DB_USER = os.getenv('DB_USER', 'admin')
DB_PASS = os.getenv('DB_PASS', 'adminpassword')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'data_eng_db')

# Create SQLAlchemy engine
# Format: postgresql://username:password@host:port/database_name
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

def clean_and_load_data():
    print("--- Starting ETL Process ---")
    
    # 1. Clean Users Data
    print("\nProcessing Users...")
    df_users = pd.read_csv('raw_users.csv')
    initial_rows = len(df_users)
    
    # Remove duplicates
    df_users = df_users.drop_duplicates(subset=['user_id'])
    
    # Remove rows with missing email (critical field)
    df_users = df_users.dropna(subset=['email'])
    
    # Standardize formats: Title case for names, lowercase for emails
    df_users['name'] = df_users['name'].str.title()
    df_users['email'] = df_users['email'].str.lower()
    
    # Convert signup_date to datetime
    df_users['signup_date'] = pd.to_datetime(df_users['signup_date'])
    
    final_rows = len(df_users)
    print(f"Users - Initial rows: {initial_rows}, Final rows: {final_rows}, Removed: {initial_rows - final_rows}")
    df_users.to_csv('cleaned_users.csv', index=False)
    
    # 2. Clean Songs Data
    print("\nProcessing Songs...")
    df_songs = pd.read_csv('raw_songs.csv')
    initial_rows = len(df_songs)
    
    # Remove duplicates
    df_songs = df_songs.drop_duplicates(subset=['song_id'])
    
    # Remove rows with missing title (critical field)
    df_songs = df_songs.dropna(subset=['title'])
    
    # Standardize formats
    df_songs['title'] = df_songs['title'].str.title()
    df_songs['artist'] = df_songs['artist'].str.title()
    
    final_rows = len(df_songs)
    print(f"Songs - Initial rows: {initial_rows}, Final rows: {final_rows}, Removed: {initial_rows - final_rows}")
    df_songs.to_csv('cleaned_songs.csv', index=False)
    
    # 3. Clean Song Plays Data
    print("\nProcessing Song Plays...")
    df_plays = pd.read_csv('raw_song_plays.csv')
    initial_rows = len(df_plays)
    
    # Remove exact duplicates
    df_plays = df_plays.drop_duplicates()
    
    # Remove rows with missing foreign keys
    df_plays = df_plays.dropna(subset=['user_id', 'song_id', 'play_timestamp'])
    
    # Convert play_timestamp to datetime
    df_plays['play_timestamp'] = pd.to_datetime(df_plays['play_timestamp'])
    
    final_rows = len(df_plays)
    print(f"Song Plays - Initial rows: {initial_rows}, Final rows: {final_rows}, Removed: {initial_rows - final_rows}")
    df_plays.to_csv('cleaned_song_plays.csv', index=False)
    
    # 4. Load Data to PostgreSQL
    print("\nLoading data into PostgreSQL...")
    try:
        # We use if_exists='replace' to recreate the tables and 'index=False' so the index isn't written as a column.
        # In a real production scenario, we would use 'append' and define strict schemas beforehand, 
        # but pandas to_sql is sufficient for this assessment to generate the schema and load the data.
        df_users.to_sql('users', engine, if_exists='replace', index=False)
        print("  - 'users' table loaded successfully.")
        
        df_songs.to_sql('songs', engine, if_exists='replace', index=False)
        print("  - 'songs' table loaded successfully.")
        
        df_plays.to_sql('song_plays', engine, if_exists='replace', index=False)
        print("  - 'song_plays' table loaded successfully.")
        
        print("\nETL Process Completed Successfully!")
    except Exception as e:
        print(f"\nError loading data to PostgreSQL: {e}")

if __name__ == "__main__":
    clean_and_load_data()
