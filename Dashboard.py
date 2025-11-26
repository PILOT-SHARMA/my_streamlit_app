import streamlit as st
import pandas as pd
import numpy as np
st.write("Hello PR1101SH🪻")
st.set_page_config(page_title="Retail Sales report by SHIKs", layout="wide")
df = pd.read_csv("retail_sales_2023_2025.csv", parse_dates=['OrderDate'])

#------page header--------
st.title("⚡️ Retail Sales Report by SHIKS")
st.caption("Overview of retail sales performance from 2023-2025")

# ------Calculations-------
total_net_sales = df['NetSales'].sum()
total_profit = df['Profit'].sum()
avg_rating = df['CustomerRating'].mean()

col1 , col2 , col3 = st.columns(3)

col1.metric("Total Net Sales", f"${total_net_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Average Rating", f"{avg_rating:.2f}")

#------Monthly net sales------
st.subheader("📈 Monthly Net Sales Trend")
data = df.groupby("Month" , as_index=False)['NetSales'].sum()
st.line_chart(data , x='Month', y='NetSales', height=400)

#-------Texts-------

st.title("CAPT SHIKS")

st.header("My Dream is to become a Commerciqal Pilot🧑‍✈️🛩️")

st.subheader("Good Afternoon Ladies and Gentlemen this is your Captain speaking from the flight deck.")

st.text("Have a great day ahead!🫶🏻")

#------Data display-------

data = pd.DataFrame({

'A': np.random.randn(10),

'B': np.random.randn(10)

})

st.write("### DataFrame Example")

st.dataframe(data) # Show interactive table

#------Widggets-------

name = st.text_input("Enter your name:") # Text box

age = st.slider("Select your age", 1, 100) # Slider widget

hobby = st.selectbox("Choose a hobby", ["Reading", "Gaming", "Travelling" , "Watching aircraft"])

# Dropdown above

# Display user input result

st.write(f"👋 Hello **{name}**, you are {age} years old and love {hobby}!")

#------Button-------
if st.button("Click Me"): # Executes when user clicks

    st.success("You clicked the button!") # Green success message

else:

    st.info("Click the button to see something cool!")

#------Line chart-------
data = pd.DataFrame({

'Year': [2018, 2019, 2020, 2021, 2022],

'Sales': [200, 250, 300, 350, 400]

})

st.title("Simple Line Chart")

st.line_chart(data.set_index('Year')) # Year on X-axis, Sales on Y-axis

#------Bar chart-------
data = pd.DataFrame({

'Product': ['Laptop', 'Phone', 'Tablet', 'Camera'],

'Sales': [500, 700, 300, 400]

})

st.title("Bar Chart Example")

st.bar_chart(data.set_index('Product'))

#------Map-------
data = pd.DataFrame({

'lat': [28.6139, 19.0760, 13.0827, 22.5726], # Delhi, Mumbai, Chennai, Kolkata

'lon': [77.2090, 72.8777, 80.2707, 88.3639]

})

st.title("Simple Map Example")

st.map(data)

#------Selectbox-------
st.title("Selectbox Example")

# Dropdown options

city = st.selectbox("Choose your city:", ["Delhi", "Mumbai", "Chennai", "Kolkata"])

st.write(f"You selected: {city}")

#------slidebar-------
st.title("Sidebar Example")

# Sidebar elements

name = st.sidebar.text_input("Enter your name")

city = st.sidebar.selectbox("Select your city", ["Delhi", "Mumbai", "Chennai",
"Kolkata"])

# Display result

st.write(f"👋 Hello **{name}** from **{city}**!")

#------Page into columns-------
st.title("Columns Example - Product Comparison")

# Create two columns

col1, col2 = st.columns(2)

with col1:

    st.header("📈 Product A")

st.write("Total Sales: 10,000 units")

st.write("Growth Rate: 15% this quarter")

st.write("Product A is performing strongly with steady monthly growth.")

with col2:

    st.header("📊 Product B")

st.write("Total Sales: 8,500 units")

st.write("Growth Rate: 20% this quarter")

st.write("Product B is growing faster but started from a lower base.")

# Summary

st.subheader("🧾 Summary")

st.write("Product A leads in total sales, while Product B shows faster growth.")

#-------Problem Statement-------
st.title("Healthcare Analytics Dashboard")

# Upload dataset

file = st.file_uploader("Upload hospital_visits.csv")

if file:

    df = pd.read_csv(file)

# Filter by Department and Doctor

    dept = st.selectbox("Select Department", df['Department'].unique())

    doc = st.selectbox("Select Doctor", df['Doctor'].unique())

    filtered = df[(df['Department'] == dept) & (df['Doctor'] == doc)]

# Group by date and take average cost

    avg_cost = filtered.groupby('Visit_Date')['Treatment_Cost'].mean()

# Line chart for average cost trend

    st.line_chart(avg_cost)

# Additional suggestion

    st.write("💡 Suggestion: A **boxplot** of Treatment Cost by Age Group "

    "can help understand which age group spends more on treatments.")

else:

    st.write("Please upload a CSV file to continue.")