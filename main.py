import sys
import read_data
import clean_data
import load_to_mysql
import mysql_connection
import visualize_data

def main():
    
    # 1. File Path
    # IMPORTANT: Ensure this path correctly points to your CSV file.
    filepath = r"C:\Users\andey\Downloads\movie_metadata.csv\movie_metadata.csv"
    
    # 2. MySQL Database Connection Details
    # IMPORTANT: Ensure these credentials are correct and your MySQL server is running.
    db_host = "localhost"
    db_port = 3306
    db_user = "root"
    db_password = "Vijay@701"
    db_name = "home"
    db_table = "movie"

    # --- Step 1: Read the Dataset ---
    print("--- Step 1: Reading the dataset ---")
    # We call the read_dataset function from the read_data module.
    # Note: The 'df' created in read_data.py itself is ignored, as we call the function directly.
    df = read_data.read_dataset(filepath)

    # Halt execution if the file was not found or was empty.
    if df is None:
        print("\nExecution halted: The dataset could not be read.")
        sys.exit() # Exit the script
    
    print("--- Dataset read successfully. ---")

    # --- Step 2: Clean the Dataset ---
    print("\n--- Step 2: Cleaning the dataset ---")
    df_clean = clean_data.clean_dataset(df)

    # Halt execution if the dataset is empty after cleaning.
    if df_clean is None or df_clean.empty:
        print("\nExecution halted: The dataset is empty after the cleaning process.")
        sys.exit()
    
    print("--- Dataset cleaned successfully. ---")

    # --- Step 3: Load the Cleaned Data into MySQL ---
    print("\n--- Step 3: Loading data into MySQL database ---")
    load_to_mysql.load_to_mysql(
        df=df_clean,
        host=db_host,
        port=db_port,
        user=db_user,
        password=db_password,
        database=db_name,
        table_name=db_table,
        if_exists="replace"  # This will replace the table each time the script runs
    )
    print(f"--- Data loading process initiated for table '{db_table}'. ---")


    # --- Step 4: Connect to MySQL for Querying and Visualization ---
    print("\n--- Step 4: Connecting to MySQL for interactive session ---")
    conn, cursor = mysql_connection.connect_mysql(
        host=db_host,
        port=db_port,
        user=db_user,
        password=db_password,
        database=db_name
    )

    # --- Step 5: Launch the Interactive Visualization Menu ---
    if conn and cursor:
        print("\n--- Step 5: Launching the interactive visualization menu ---")
        # This function contains the while loop for user interaction
        visualize_data.visualization_menu(cursor)

        # The connection is closed after the user exits the menu.
        cursor.close()
        conn.close()
        print("\nMySQL connection has been closed. Program finished.")
    else:
        print("\nExecution halted: Could not establish a connection to the database for the interactive session.")
        sys.exit()


if __name__ == "__main__":
    
    main()