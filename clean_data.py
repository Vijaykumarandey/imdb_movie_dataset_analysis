import pandas as pd

def clean_dataset(dataset: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans the movie dataset using custom rules:
    - Drops duplicates.
    - Handles missing values for numeric and categorical columns.
    - Applies column-specific filling strategies.
    - Encodes 'color' as 1 for 'Color' and 0 for 'Black and White'.
    """
    if dataset is None or dataset.empty:
        print("Dataset is empty or None. Skipping cleaning.")
        return dataset

    print("Starting dataset cleaning...")

    # 1. Drop duplicate rows
    initial_shape = dataset.shape
    dataset = dataset.drop_duplicates()
    print(f"Removed {initial_shape[0] - dataset.shape[0]} duplicate rows.")
    print(f"Dataset shape after removing duplicates: {dataset.shape}")

    # 2. Identify numerical and categorical columns
    numerical_cols = [col for col in dataset.columns if dataset[col].dtype != 'object']
    categorical_cols = [col for col in dataset.columns if dataset[col].dtype == 'object']
    print(f"Numerical columns: {numerical_cols}")
    print(f"Categorical columns: {categorical_cols}")

    # 3. Handle 'color' column
    if 'color' in dataset.columns:
        print(f"Unique colors: {dataset.color.unique()}, Count: {dataset.color.nunique()}")
        color_mode = dataset['color'].mode().iloc[0]
        dataset['color'] = dataset['color'].fillna(color_mode)
        # Map 'Color' to 1 and ' Black and White' to 0
        dataset['color'] = dataset['color'].map({'Color': 1, ' Black and White': 0})
        print("Mapped 'color' column to numeric values.")

    # 4. Drop rows with missing critical categorical data
    for col in ['director_name', 'actor_2_name', 'actor_3_name', 'plot_keywords']:
        if col in dataset.columns:
            dataset = dataset.dropna(axis=0, subset=[col])

    # 5. Fill missing numeric values
    if 'num_critic_for_reviews' in dataset.columns:
        median_value = dataset['num_critic_for_reviews'].median()
        dataset['num_critic_for_reviews'] = dataset['num_critic_for_reviews'].fillna(median_value)

    if 'duration' in dataset.columns:
        median_value = dataset['duration'].median()
        dataset['duration'] = dataset['duration'].fillna(median_value)

    if 'director_facebook_likes' in dataset.columns:
        mean_value = dataset['director_facebook_likes'].mean()
        dataset['director_facebook_likes'] = dataset['director_facebook_likes'].fillna(mean_value)

    if 'actor_3_facebook_likes' in dataset.columns:
        mean_value = dataset['actor_3_facebook_likes'].mean()
        dataset['actor_3_facebook_likes'] = dataset['actor_3_facebook_likes'].fillna(mean_value)

    if 'actor_1_facebook_likes' in dataset.columns:
        mean_value = dataset['actor_1_facebook_likes'].mean()
        dataset['actor_1_facebook_likes'] = dataset['actor_1_facebook_likes'].fillna(mean_value)

    # 6. Drop rows with missing gross or budget
    for col in ['gross', 'budget']:
        if col in dataset.columns:
            dataset = dataset.dropna(axis=0, subset=[col])

    if 'facenumber_in_poster' in dataset.columns:
        median_value = dataset['facenumber_in_poster'].median()
        dataset['facenumber_in_poster'] = dataset['facenumber_in_poster'].fillna(median_value)

    # 7. Fill language
    if 'language' in dataset.columns:
        language_mode = dataset['language'].mode().iloc[0]
        dataset['language'] = dataset['language'].fillna(language_mode)

    # 8. Fill content_rating
    if 'content_rating' in dataset.columns:
        dataset['content_rating'] = dataset['content_rating'].fillna('Not Rated')

    # 9. Fill aspect_ratio
    if 'aspect_ratio' in dataset.columns:
        aspect_ratio_mode = dataset['aspect_ratio'].mode().iloc[0]
        dataset['aspect_ratio'] = dataset['aspect_ratio'].fillna(aspect_ratio_mode)

    print("Dataset cleaning complete.")
    return dataset


if __name__ == "__main__":
    # Example usage
    from read_data import read_dataset
    
    filepath = r"C:\Users\andey\Downloads\movie_metadata.csv\movie_metadata.csv"
    df = read_dataset(filepath)
    if df is not None:
        df_clean = clean_dataset(df)
        print(df_clean.head())
        print(df_clean.info())
        print(df_clean.isnull().sum())
