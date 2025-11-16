import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import plotly.express as px

# Load the data
data = pd.read_csv(r'D:\code floders\PYTHON-4\streamlit_website\India_data.csv')

# Optional: Display first few rows in console for debugging
print(data.head())

# Generate list of states and add 'OVERALL INDIA'
state_list = list(data['State name'].unique())
state_list.insert(0, "OVERALL INDIA")

# Sidebar UI
st.sidebar.title("INDIA INFORMATION ON MAP")
option = st.sidebar.selectbox('Select the State', state_list)

# Parameter selectors
primray_list = sorted(data.columns[5:])
primary = st.sidebar.selectbox("Select Primary Parameter", primray_list)
secondary = st.sidebar.selectbox("Select Secondary Parameter", primray_list)

# Plot button
plot = st.sidebar.button("PLOT GRAPH")

# Plotting logic
if plot:
    if option == "OVERALL INDIA":
        fig = px.scatter_mapbox(
            data,
            lat="Latitude",
            lon="Longitude",
            size=primary,
            color=secondary,
            zoom=3,
            size_max=40,
            mapbox_style="carto-positron",
            hover_name="District",
            width=1200,
            height=700
        )
        st.plotly_chart(fig)

    else:
        # Filter data for the selected state
        state_data = data[data['State name'] == option]

        fig = px.scatter_mapbox(
            state_data,
            lat="Latitude",
            lon="Longitude",
            size=primary,
            color=secondary,
            zoom=5,
            size_max=40,
            mapbox_style="carto-positron",
            hover_name="District",
            width=1200,
            height=700
        )
        st.plotly_chart(fig)
