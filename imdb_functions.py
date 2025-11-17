import pandas as pd

def load_data(path="results_with_crew.csv"):
    return pd.read_csv(path)

def get_top_movies_in_year_range(df, start_year, end_year, top_n=10):
    df_filtered = df[(df['startYear'] >= start_year) & (df['startYear'] <= end_year)]
    df_sorted = df_filtered.sort_values(by="averageRating", ascending=False)
    return df_sorted[["primaryTitle", "startYear", "averageRating"]].head(top_n)
