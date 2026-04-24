import pandas as pd
import numpy as np
import streamlit as st

import plotly.express as px

# Set page configuration
st.set_page_config(page_title="Data Analysis", layout="wide")

# Title
st.title("Data Analysis Dashboard")

# Sidebar
st.sidebar.header("Settings")

# Main content
st.header("Welcome")
st.write("Start building your data analysis application here.")