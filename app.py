
#Import Libraries
import streamlit as st
import pandas as pd
import plotly.express as px

#Dashboard Title
st.title('Netflix Content Analysis')

#Load Dataset
df=pd.read_csv('netflix_titles.csv')
st.dataframe(df.head(10))

#Charts and Graphs
#Pie Chart :
x=df['type'].value_counts()
fig=px.pie(
    names=x.index,
    values=x.values,
    title='Movies v/s TV Shows',
    color_discrete_sequence=['pink','red'],
    width=500,
    height=500

)
st.plotly_chart(fig)

#Line Chart :
x=df['release_year'].value_counts()
fig=px.line(
    x=x.values,
    y=x.index,
    title='Growing phase of Netflix',
    labels={'x':'Counts','y':'Release Year'},
    width=700,
    height=400,
    color_discrete_sequence=["blue"]
)
st.plotly_chart(fig)

#Horizontal Bar Graph :
x=df['country'].value_counts().head(10)
fig=px.bar(
    x=x.values,
    y=x.index,
    title='Top 10 Production Countries ',
    orientation='h',
    color_discrete_sequence=[' rosybrown'],
    width=700,
    height=400
)
st.plotly_chart(fig)

#Vertical Bar Graph :
x = df['rating'].value_counts().head(10)
fig = px.bar(
    x=x.index,
    y=x.values,
    orientation='v',
    title='Maturity Ratings',
    color_discrete_sequence=['olive'],
    labels={'x':'Ratings', 'y':'Counts'},
    width=700,
    height=400
)
st.plotly_chart(fig)

#TreeMap :
x=df['listed_in'].value_counts().head(10)
fig = px.treemap(
    names=x.index,
    parents=[' ']*len(x),
    values=x.values,
    title='Most Popular Genre',
    color=x.values,
    color_continuous_scale='Reds',
    width=700,
    height=400
)
st.plotly_chart(fig)

#Slidebar
st.sidebar.title("Netflix Filters")

#Dropdown filter
s=st.sidebar.selectbox(
    "Select Type",
    df['type'].unique()
)

# KPI Cards
total_titles = len(df)
movies = len(df[df['type'] == 'Movie'])
tvshows = len(df[df['type'] == 'TV Show'])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Titles", total_titles)

with col2:
    st.metric("Movies", movies)

with col3:
    st.metric("TV Shows", tvshows)
