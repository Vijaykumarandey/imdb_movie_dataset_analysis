# import mysql.connector

# def connect_mysql(host, port, user, password, database):
#     """
#     Connect to the MySQL database.
#     """
#     try:
#         conn = mysql.connector.connect(
#             host=host,
#             port=port,
#             user=user,
#             password=password,
#             database=database
#         )
#         cursor = conn.cursor()
#         print(f"Connected to database '{database}' successfully.")
#         return conn, cursor
#     except mysql.connector.Error as err:
#         print(f"Error: {err}")
#         return None, None


# def run_query(cursor, query, description="Query Result"):
#     """
#     Executes a query and prints results.
#     """
#     print(f"\n--- {description} ---")
#     try:
#         cursor.execute(query)
#         results = cursor.fetchall()
#         for row in results:
#             print(row)
#         return results
#     except mysql.connector.Error as err:
#         print(f"Query Error: {err}")
#         return []


# def display_menu():
#     """
#     Display the query menu.
#     """
#     print("\nSelect a query to execute:")
#     print("1. Show first 10 movies")
#     print("2. Top 10 movies by IMDb score")
#     print("3. Top 5 directors by average IMDb score")
#     print("4. Average gross earnings by country")
#     print("5. Movies with the highest budget")
#     print("6. Total movies per director (top 5)")
#     print("7. Average IMDb score by genre")
#     print("8. Top 10 movies by number of voted users")
#     print("9. Most popular actors by total Facebook likes")
#     print("10. Movies released after 2010 with IMDb score > 8")
#     print("0. Exit")


# def execute_query_by_choice(cursor, choice):
#     """
#     Execute query based on the user's choice.
#     """
#     queries = {
#         1: ("SELECT movie_title, director_name, imdb_score FROM movie LIMIT 10;", "First 10 Movies"),
#         2: ("SELECT movie_title, imdb_score FROM movie ORDER BY imdb_score DESC LIMIT 10;", "Top 10 Movies by IMDb Score"),
#         3: ("SELECT director_name, AVG(imdb_score) AS avg_score FROM movie GROUP BY director_name ORDER BY avg_score DESC LIMIT 5;", "Top 5 Directors by Average IMDb Score"),
#         4: ("SELECT country, AVG(gross) AS avg_gross FROM movie GROUP BY country ORDER BY avg_gross DESC LIMIT 5;", "Top 5 Countries by Average Gross"),
#         5: ("SELECT movie_title, budget FROM movie ORDER BY budget DESC LIMIT 5;", "Top 5 Movies by Budget"),
#         6: ("SELECT director_name, COUNT(*) AS movie_count FROM movie GROUP BY director_name ORDER BY movie_count DESC LIMIT 5;", "Top 5 Directors by Movie Count"),
#         7: ("SELECT genres, AVG(imdb_score) AS avg_score FROM movie GROUP BY genres ORDER BY avg_score DESC LIMIT 5;", "Top 5 Genres by IMDb Score"),
#         8: ("SELECT movie_title, num_voted_users FROM movie ORDER BY num_voted_users DESC LIMIT 10;", "Top 10 Movies by Voted Users"),
#         9: ("SELECT actor_1_name, SUM(actor_1_facebook_likes) AS total_likes FROM movie GROUP BY actor_1_name ORDER BY total_likes DESC LIMIT 5;", "Top 5 Actors by Facebook Likes"),
#         10: ("SELECT movie_title, title_year, imdb_score FROM movie WHERE title_year > 2010 AND imdb_score > 8 ORDER BY imdb_score DESC LIMIT 5;", "Top Movies After 2010 with IMDb > 8"),
#     }

#     if choice in queries:
#         query, description = queries[choice]
#         run_query(cursor, query, description)
#     elif choice == 0:
#         print("Exiting...")
#     else:
#         print("Invalid choice. Please try again.")


# if __name__ == "__main__":
#     # MySQL connection details
#     host = "localhost"
#     port = 3306
#     user = "root"
#     password = "Vijay@701"
#     database = "home"

#     # Connect to MySQL
#     conn, cursor = connect_mysql(host, port, user, password, database)

#     if cursor:
#         while True:
#             display_menu()
#             try:
#                 choice = int(input("\nEnter your choice (0 to exit): "))
#             except ValueError:
#                 print("Invalid input. Please enter a number between 0 and 10.")
#                 continue

#             if choice == 0:
#                 break

#             execute_query_by_choice(cursor, choice)

#         # Close connection
#         cursor.close()
#         conn.close()
#         print("\nConnection closed.")


import mysql.connector
import pandas as pd

def connect_mysql(host, port, user, password, database):
    """
    Connect to the MySQL database.
    """
    try:
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        cursor = conn.cursor()
        print(f"Connected to database '{database}' successfully.")
        return conn, cursor
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None, None


def run_query(cursor, query, description="Query Result"):
    """
    Executes a query and returns results as a pandas DataFrame.
    """
    print(f"\n--- {description} ---")
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]  # Extract column names
        df = pd.DataFrame(rows, columns=columns)
        print(df)  # Display query results
        return df
    except mysql.connector.Error as err:
        print(f"Query Error: {err}")
        return pd.DataFrame()  # Return empty DataFrame on error


def display_menu():
    """
    Display the query menu.
    """
    print("\nSelect a query to execute:")
    print("1. Show first 10 movies")
    print("2. Top 10 movies by IMDb score")
    print("3. Top 5 directors by average IMDb score")
    print("4. Average gross earnings by country")
    print("5. Movies with the highest budget")
    print("6. Total movies per director (top 5)")
    print("7. Average IMDb score by genre")
    print("8. Top 10 movies by number of voted users")
    print("9. Most popular actors by total Facebook likes")
    print("10. Movies released after 2010 with IMDb score > 8")
    print("0. Exit")


def execute_query_by_choice(cursor, choice):
    """
    Execute query based on the user's choice.
    """
    queries = {
        1: ("SELECT movie_title, director_name, imdb_score FROM movie LIMIT 10;", "First 10 Movies"),
        2: ("SELECT movie_title, imdb_score FROM movie ORDER BY imdb_score DESC LIMIT 10;", "Top 10 Movies by IMDb Score"),
        3: ("SELECT director_name, AVG(imdb_score) AS avg_score FROM movie GROUP BY director_name ORDER BY avg_score DESC LIMIT 5;", "Top 5 Directors by Average IMDb Score"),
        4: ("SELECT country, AVG(gross) AS avg_gross FROM movie GROUP BY country ORDER BY avg_gross DESC LIMIT 5;", "Top 5 Countries by Average Gross"),
        5: ("SELECT movie_title, budget FROM movie ORDER BY budget DESC LIMIT 5;", "Top 5 Movies by Budget"),
        6: ("SELECT director_name, COUNT(*) AS movie_count FROM movie GROUP BY director_name ORDER BY movie_count DESC LIMIT 5;", "Top 5 Directors by Movie Count"),
        7: ("SELECT genres, AVG(imdb_score) AS avg_score FROM movie GROUP BY genres ORDER BY avg_score DESC LIMIT 5;", "Top 5 Genres by IMDb Score"),
        8: ("SELECT movie_title, num_voted_users FROM movie ORDER BY num_voted_users DESC LIMIT 10;", "Top 10 Movies by Voted Users"),
        9: ("SELECT actor_1_name, SUM(actor_1_facebook_likes) AS total_likes FROM movie GROUP BY actor_1_name ORDER BY total_likes DESC LIMIT 5;", "Top 5 Actors by Facebook Likes"),
        10: ("SELECT movie_title, title_year, imdb_score FROM movie WHERE title_year > 2010 AND imdb_score > 8 ORDER BY imdb_score DESC LIMIT 5;", "Top Movies After 2010 with IMDb > 8"),
    }

    if choice in queries:
        query, description = queries[choice]
        return run_query(cursor, query, description)
    elif choice == 0:
        print("Exiting...")
        return pd.DataFrame()
    else:
        print("Invalid choice. Please try again.")
        return pd.DataFrame()


if __name__ == "__main__":
    # MySQL connection details
    host = "localhost"
    port = 3306
    user = "root"
    password = "Vijay@701"
    database = "home"

    # Connect to MySQL
    conn, cursor = connect_mysql(host, port, user, password, database)

    if cursor:
        while True:
            display_menu()
            try:
                choice = int(input("\nEnter your choice (0 to exit): "))
            except ValueError:
                print("Invalid input. Please enter a number between 0 and 10.")
                continue

            if choice == 0:
                break

            execute_query_by_choice(cursor, choice)

        # Close connection
        cursor.close()
        conn.close()
        print("\nConnection closed.")
