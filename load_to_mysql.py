import pandas as pd
import sqlalchemy
from urllib.parse import quote_plus 


def create_movie_table(engine, table_name="movie"):
    
    create_table_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        color INT,
        director_name VARCHAR(100),
        num_critic_for_reviews FLOAT,
        duration FLOAT,
        director_facebook_likes FLOAT,
        actor_3_facebook_likes FLOAT,
        actor_2_name VARCHAR(100),
        actor_1_facebook_likes FLOAT,
        gross FLOAT,
        genres VARCHAR(200),
        actor_1_name VARCHAR(100),
        movie_title VARCHAR(200),
        num_voted_users INT,
        cast_total_facebook_likes INT,
        actor_3_name VARCHAR(100),
        facenumber_in_poster FLOAT,
        plot_keywords TEXT,
        movie_imdb_link VARCHAR(300),
        num_user_for_reviews FLOAT,
        language VARCHAR(50),
        country VARCHAR(50),
        content_rating VARCHAR(50),
        budget FLOAT,
        title_year FLOAT,
        actor_2_facebook_likes FLOAT,
        imdb_score FLOAT,
        aspect_ratio FLOAT,
        movie_facebook_likes INT
    );
    """
    with engine.connect() as conn:
        conn.execute(sqlalchemy.text(create_table_query))
    print(f"Table '{table_name}' is ready in the database.")


def load_to_mysql(
    df: pd.DataFrame,
    host: str,
    port: int,
    user: str,
    password: str,
    database: str,
    table_name: str = "movie",
    if_exists: str = "replace"
):
   
    if df is None or df.empty:
        print("DataFrame is empty or None. Skipping SQL load.")
        return

    try:
        # Encode password for URL
        encoded_password = quote_plus(password)

        # MySQL connection URL for SQLAlchemy
        db_url = f"mysql+mysqlconnector://{user}:{encoded_password}@{host}:{port}/{database}"
        engine = sqlalchemy.create_engine(db_url)

        # Ensure table exists
        create_movie_table(engine, table_name)

        # Load DataFrame into MySQL
        df.to_sql(table_name, con=engine, if_exists=if_exists, index=False)
        print(f"Data successfully loaded into MySQL table '{table_name}' in database '{database}'.")
    except Exception as e:
        print(f"Error while loading data into MySQL: {e}")


if __name__ == "__main__":
    # Example usage
    from read_data import read_dataset
    from clean_data import clean_dataset

    # 1. Read dataset
    filepath = r"C:\Users\andey\Downloads\movie_metadata.csv\movie_metadata.csv"
    df = read_dataset(filepath)

    # 2. Clean dataset
    df_clean = clean_dataset(df)

    # 3. MySQL connection details
    host = "localhost"
    port = 3306
    user = "root"
    password = "Vijay@701"
    database = "home"
    table_name = "movie"

    # 4. Load into MySQL
    load_to_mysql(df_clean, host, port, user, password, database, table_name)

    
