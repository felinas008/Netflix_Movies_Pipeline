
#  1. IMPORT MODULES


import streamlit as st
import pandas as pd

from snowflake.snowpark.context import get_active_session

session = get_active_session()
st.success("Snowflake connection successful!")

# 2. LOAD TABLE

df = session.table("NETFLIX_DB.NETFLIX_SCHEMA.NETFLIX_DATA").to_pandas()

st.write("Netflix Dataset")
st.dataframe(df.head(10))

st.write("Total Rows:", len(df))
st.write("Total Columns:", len(df.columns))

# 3. VISUALIZATIONS

# 1. Movies vs TV Shows

st.subheader("Movies vs TV Shows")

result1 = df.groupby('TYPE').size().reset_index(name='Total Content')

st.bar_chart(
    result1,
    x='TYPE',
    y='Total Content'
)
# 2. Content Added by Year

st.subheader("Content Added by Year")

df['DATE_ADDED'] = pd.to_datetime(
    df['DATE_ADDED'].str.strip(),
    format='%B %d, %Y',
    errors='coerce'
)

df['YEAR_ADDED'] = df['DATE_ADDED'].dt.year

result2 = (
    df.groupby('YEAR_ADDED')
    .size()
    .reset_index(name='Total Content')
    .sort_values('YEAR_ADDED')
)

st.line_chart(
    result2,
    x='YEAR_ADDED',
    y='Total Content'
)
# 3. Top 10 Countries

st.subheader("Top 10 Countries")

result3 = (
    df['COUNTRY']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
    .reset_index()
)

result3.columns = ['Country', 'Total Content']

st.bar_chart(
    result3,
    x='Country',
    y='Total Content',
    horizontal=True
)
# 4. Top 10 Genres

st.subheader("Top 10 Genres")

result4 = (
    df['LISTED_IN']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
    .reset_index()
)

result4.columns = ['Genre', 'Total Content']

st.bar_chart(
    result4,
    x='Genre',
    y='Total Content',
    horizontal=True
)
# 5. Ratings Distribution

st.subheader("Ratings Distribution")

result5 = (
    df['RATING']
    .dropna()
    .value_counts()
    .reset_index()
)

result5.columns = ['Rating', 'Total Content']

st.bar_chart(
    result5,
    x='Rating',
    y='Total Content'
)
# 6. Top 10 Directors

st.subheader("Top 10 Directors")

result6 = (
    df['DIRECTOR']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
    .reset_index()
)

result6.columns = ['Director', 'Total Titles']

st.bar_chart(
    result6,
    x='Director',
    y='Total Titles',
    horizontal=True
)
# 7. Content by Release Decade

st.subheader("Content by Release Decade")

df['RELEASE_DECADE'] = (
    df['RELEASE_YEAR'] // 10
) * 10

result7 = (
    df.groupby('RELEASE_DECADE')
    .size()
    .reset_index(name='Total Content')
    .sort_values('RELEASE_DECADE')
)

st.bar_chart(
    result7,
    x='RELEASE_DECADE',
    y='Total Content'
)

# 8. Average Movie Duration and TV Show Seasons

st.subheader("Average Duration")

# Average Movie Duration

movie_duration = (
    df[df['TYPE'] == 'Movie']['DURATION']
    .str.replace(' min', '', regex=False)
    .pipe(pd.to_numeric, errors='coerce')
    .mean()
)

# 9. Average TV Show Seasons

tv_seasons = (
    df[df['TYPE'] == 'TV Show']['DURATION']
    .str.extract(r'(\d+)')[0]
    .pipe(pd.to_numeric, errors='coerce')
    .mean()
)

col1, col2 = st.columns(2)

col1.metric(
    "Average Movie Duration",
    f"{movie_duration:.2f} minutes"
)

col2.metric(
    "Average TV Show Seasons",
    f"{tv_seasons:.2f}"
)


#  BUSINESS FINDINGS

st.divider()

st.header("Business Findings")

st.write("""
1. Movies account for approximately 69.62% of the total Netflix content.

2. TV Shows account for approximately 30.38% of the total content.

3. The United States contributes the largest amount of content.

4. 2019 recorded the highest number of titles added to Netflix.

5. TV-MA is the most common content rating.

6. The 2010s represent the largest release decade in the dataset.

7. The average movie duration is approximately 99.56 minutes.

8. The average TV Show has approximately 3.32 seasons.
""")

st.success("Netflix Content Analytics Dashboard Completed!")