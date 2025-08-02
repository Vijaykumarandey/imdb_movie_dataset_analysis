import matplotlib.pyplot as plt
import pandas as pd
from mysql_connection import connect_mysql, execute_query_by_choice, display_menu


def plot_bar(df, x_col, y_col, title, xlabel, ylabel, color='skyblue', horizontal=False):
    """
    Bar chart visualization (horizontal or vertical).
    """
    plt.figure(figsize=(10, 5))
    if horizontal:
        plt.barh(df[x_col], df[y_col], color=color)
        plt.ylabel(xlabel)
        plt.xlabel(ylabel)
    else:
        plt.bar(df[x_col], df[y_col], color=color)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.xticks(rotation=45, ha='right')
    plt.title(title)
    plt.tight_layout()
    plt.show()


def plot_pie(df, labels_col, values_col, title):
    """
    Pie chart visualization.
    """
    plt.figure(figsize=(8, 8))
    plt.pie(df[values_col], labels=df[labels_col], autopct='%1.1f%%', startangle=140)
    plt.title(title)
    plt.tight_layout()
    plt.show()


def plot_histogram(df, column, bins=10, color='blue', title=None):
    """
    Histogram visualization.
    """
    plt.figure(figsize=(8, 5))
    plt.hist(df[column], bins=bins, color=color, edgecolor='black')
    plt.title(title or f"Histogram of {column}")
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()


def plot_line(df, x_col, y_col, title, xlabel, ylabel, color='red'):
    """
    Line chart visualization.
    """
    plt.figure(figsize=(10, 5))
    plt.plot(df[x_col], df[y_col], marker='o', color=color)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


def visualize_query(choice, cursor):
    """
    Fetch query results and visualize them using multiple chart types.
    """
    df = execute_query_by_choice(cursor, choice)

    if df is None or len(df) == 0:
        print("No data returned for visualization.")
        return

    df = pd.DataFrame(df, columns=[col[0] for col in cursor.description])  # Convert list to DataFrame

    # Visualization logic
    if choice == 1:  # First 10 Movies by IMDb Score
        plot_bar(df, 'movie_title', 'imdb_score', 'First 10 Movies by IMDb Score', 'Movie Title', 'IMDb Score', color='skyblue', horizontal=True)

    elif choice == 2:  # Top 10 Movies by IMDb Score
        plot_bar(df, 'movie_title', 'imdb_score', 'Top 10 Movies by IMDb Score', 'Movie Title', 'IMDb Score', color='orange', horizontal=True)

    elif choice == 3:  # Top 5 Directors by Avg IMDb Score
        plot_bar(df, 'director_name', 'avg_score', 'Top 5 Directors by IMDb Score', 'Director', 'Avg IMDb Score', color='green')
        plot_pie(df, 'director_name', 'avg_score', 'Top 5 Directors by IMDb Score (Pie)')

    elif choice == 4:  # Top 5 Countries by Average Gross
        plot_bar(df, 'country', 'avg_gross', 'Top 5 Countries by Average Gross', 'Country', 'Average Gross', color='purple')
        plot_pie(df, 'country', 'avg_gross', 'Average Gross by Country')

    elif choice == 5:  # Top 5 Movies by Budget
        plot_bar(df, 'movie_title', 'budget', 'Top 5 Movies by Budget', 'Movie Title', 'Budget', color='red', horizontal=True)

    elif choice == 6:  # Top 5 Directors by Movie Count
        plot_bar(df, 'director_name', 'movie_count', 'Top 5 Directors by Movie Count', 'Director', 'Movie Count', color='brown')
        plot_pie(df, 'director_name', 'movie_count', 'Top 5 Directors by Movie Count (Pie)')

    elif choice == 7:  # Top 5 Genres by IMDb Score
        plot_bar(df, 'genres', 'avg_score', 'Top 5 Genres by IMDb Score', 'Genres', 'Avg IMDb Score', color='blue')
        plot_histogram(df, 'avg_score', bins=5, color='orange', title='Distribution of Avg IMDb Score by Genre')

    elif choice == 8:  # Top 10 Movies by Voted Users
        plot_bar(df, 'movie_title', 'num_voted_users', 'Top 10 Movies by Voted Users', 'Movie Title', 'Voted Users', color='green', horizontal=True)

    elif choice == 9:  # Top 5 Actors by Facebook Likes
        plot_bar(df, 'actor_1_name', 'total_likes', 'Top 5 Actors by Facebook Likes', 'Actor', 'Total Likes', color='pink')
        plot_pie(df, 'actor_1_name', 'total_likes', 'Facebook Likes by Actor')

    elif choice == 10:  # Top Movies After 2010 with IMDb > 8
        plot_line(df, 'movie_title', 'imdb_score', 'Top Movies After 2010 with IMDb > 8', 'Movie Title', 'IMDb Score', color='darkblue')

    else:
        print("No visualization available for this choice.")


def visualization_menu(cursor):
    """
    Combined menu for both SQL queries and visualization.
    """
    while True:
        display_menu()
        try:
            choice = int(input("\nEnter your choice (0 to exit): "))
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 10.")
            continue

        if choice == 0:
            print("Exiting visualization menu.")
            break

        visualize_query(choice, cursor)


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
        visualization_menu(cursor)
        cursor.close()
        conn.close()
        print("\nConnection closed.")


