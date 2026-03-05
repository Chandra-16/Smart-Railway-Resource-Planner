import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()

routes = [
    "Delhi-Mumbai",
    "Chennai-Bangalore",
    "Hyderabad-Delhi",
    "Kolkata-Chennai",
    "Mumbai-Ahmedabad"
]

data = []

for i in range(5000):

    route = random.choice(routes)

    date = fake.date_between(start_date="-1y", end_date="today")
    hour = random.randint(0,23)

    weekend = 1 if date.weekday() >=5 else 0
    holiday = random.choice([0,0,0,1])

    base_passengers = random.randint(200,900)

    if weekend:
        base_passengers += random.randint(50,200)

    if holiday:
        base_passengers += random.randint(100,300)

    coaches = random.randint(8,16)

    platform = random.randint(1,10)

    data.append([
        f"T{random.randint(1000,9999)}",
        route,
        date,
        hour,
        base_passengers,
        coaches,
        platform,
        weekend,
        holiday
    ])

df = pd.DataFrame(data, columns=[
    "train_id",
    "route",
    "date",
    "hour",
    "passenger_count",
    "coaches",
    "platform",
    "weekend",
    "holiday"
])

df.to_csv("data/railway_data.csv", index=False)

print("Dataset created!")