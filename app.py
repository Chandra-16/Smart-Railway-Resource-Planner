import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

df = pd.read_csv("data/railway_data.csv")

st.title("Smart Railway Resource Planner")

st.subheader("Passenger Demand based on Route")

route_demand = df.groupby("route")["passenger_count"].mean().reset_index()

fig = px.bar(route_demand,
             x="route",
             y="passenger_count")

st.plotly_chart(fig)

model = pickle.load(open("model/demand_model.pkl","rb"))

st.subheader("Predict Passenger Demand")

route = st.selectbox("Route", df["route"].unique())

hour = st.slider("Hour",0,23)

weekend = st.selectbox("Weekend",[0,1])

holiday = st.selectbox("Holiday",[0,1])

coaches = st.slider("Number of Coaches",8,16)

platform = st.slider("Platform",1,10)

routes = [
"Chennai-Bangalore",
"Delhi-Mumbai",
"Hyderabad-Delhi",
"Kolkata-Chennai",
"Mumbai-Ahmedabad"
]

input_data = {
    "hour": hour,
    "coaches": coaches,
    "platform": platform,
    "weekend": weekend,
    "holiday": holiday
}

# add route dummy columns
for r in routes:
    input_data[f"route_{r}"] = 1 if r == route else 0

input_df = pd.DataFrame([input_data])

prediction = model.predict(input_df)
st.write("Predicted Passenger Count:", int(prediction[0]))
capacity = coaches * 72

occupancy = prediction[0] / capacity

if occupancy > 1.1:
    rec = "Run Special Train"
elif occupancy > 0.9:
    rec = "Add Extra Coach"
elif occupancy > 0.7:
    rec = "Monitor Demand"
else:
    rec = "No Change Needed"

st.write("Recommendation:", rec)

fig = px.histogram(
    df,
    x="hour",
    y="passenger_count",
)

fig.update_traces(
    marker_line_color="black",
    marker_line_width=1
)

st.plotly_chart(fig)