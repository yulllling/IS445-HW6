
import streamlit as st
import pandas as pd
import altair as alt

url = "https://raw.githubusercontent.com/UIUC-iSchool-DataViz/is445_data/main/building_inventory.csv"

df = pd.read_csv(url)

df = df[df["Square Footage"] > 0]

st.title("Illinois Building Inventory")

st.write("This app explores the building inventory data in Illinois.")

# Visualization 1

st.subheader("Average Building Size by Usage")

average_size = df.groupby("Usage Description")["Square Footage"].mean().reset_index()

chart1 = alt.Chart(average_size).mark_bar(color="steelblue").encode(
    x=alt.X("Usage Description:N", title="Building Usage"),
    y=alt.Y("Square Footage:Q", title="Average Square Footage")
)

st.altair_chart(chart1)

st.write("""
This bar chart shows the average building size for different
building uses. I used a bar chart because it is easy to compare
values across different categories. The x-axis shows building
usage, and the y-axis shows the average square footage.
I used the same blue color for all bars to keep the chart simple.
If I had more time, I would also compare the building sizes
in different locations.
""")

# Visualization 2

st.subheader("Building Size and Construction Year")

counties = sorted(df["County"].dropna().unique())

county = st.selectbox("Select a county", counties)

selected_data = df[df["County"] == county]

selected_data = selected_data[selected_data["Year Constructed"] > 0]

chart2 = alt.Chart(selected_data).mark_circle(
    color="orange",
    size=60,
    opacity=0.6
).encode(
    x=alt.X("Year Constructed:Q", title="Construction Year",
            scale=alt.Scale(zero=False)),
    y=alt.Y("Square Footage:Q", title="Square Footage"),
    tooltip=["Year Constructed", "Square Footage", "County"]
)

st.altair_chart(chart2)

st.write("""
This scatter plot shows the relationship between construction
year and building size. Each point represents a building record.
I used a scatter plot because both variables are numerical.
I chose orange points with some transparency so overlapping
points are easier to see. The dropdown menu allows users to
explore buildings in different counties. If I had more time,
I would add a filter for different building uses.
""")
