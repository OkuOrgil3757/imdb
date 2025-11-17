import streamlit as st
from imdb_functions import load_data, get_top_movies_in_year_range

st.title("Top IMDB Movies by Year 🎬")

df = load_data()

year_range = st.slider("Select year range:", min_value=1915, max_value=2025, value=(2000, 2010))
top_n = st.slider("How many movies?", min_value=1, max_value=50, value=1)

result = get_top_movies_in_year_range(df, year_range[0], year_range[1], top_n)

st.dataframe(result)
