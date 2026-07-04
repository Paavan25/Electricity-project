"""
EV Charging Dataset Generator
Random Forest ML Project
Generate 10000 synthetic EV charging records
"""

import pandas as pd
import numpy as np
import os


np.random.seed(42)

NUM_RECORDS = 10000


VEHICLE_TYPES = [
    "Bike",
    "Car",
    "Bus"
]


CHARGER_POWERS = [
    3.3,
    7.2,
    11,
    22,
    50
]


def generate_dataset():

    print("EV Dataset Generation Started")

    data = []


    for i in range(NUM_RECORDS):

        vehicle_type = np.random.choice(VEHICLE_TYPES)


        # Different range based on vehicle
        if vehicle_type == "Bike":
            battery_capacity = np.random.uniform(3, 15)

        elif vehicle_type == "Car":
            battery_capacity = np.random.uniform(30, 120)

        else:
            battery_capacity = np.random.uniform(150, 350)


        battery_capacity = round(battery_capacity,2)


        current_battery_pct = round(
            np.random.uniform(5,70),
            2
        )


        target_battery_pct = round(
            np.random.uniform(
                current_battery_pct + 10,
                100
            ),
            2
        )


        charger_power = np.random.choice(
            CHARGER_POWERS
        )


        electricity_price = round(
            np.random.uniform(5,15),
            2
        )


        # --------------------
        # ML TARGET LOGIC
        # --------------------


        battery_difference = (
            target_battery_pct -
            current_battery_pct
        )


        # energy formula

        energy_required = (
            battery_capacity *
            battery_difference /
            100
        )


        # charging loss

        loss = np.random.uniform(
            1.05,
            1.15
        )


        energy_required = (
            energy_required *
            loss
        )


        # duration

        charging_duration = (
            energy_required /
            charger_power
        )


        # cost

        charging_cost = (
            energy_required *
            electricity_price
        )


        # Add small randomness

        charging_cost += np.random.uniform(
            -5,
            5
        )

        charging_duration += np.random.uniform(
            -0.05,
            0.05
        )


        charging_cost = max(
            1,
            charging_cost
        )


        charging_duration = max(
            0.1,
            charging_duration
        )



        data.append({

            "vehicle_type":
            vehicle_type,


            "battery_capacity_kwh":
            battery_capacity,


            "current_battery_pct":
            current_battery_pct,


            "target_battery_pct":
            target_battery_pct,


            "charger_power_kw":
            charger_power,


            "electricity_price":
            electricity_price,


            "charging_cost":
            round(charging_cost,2),


            "charging_duration_hours":
            round(charging_duration,2),


            "energy_required_kwh":
            round(energy_required,2)

        })



    df = pd.DataFrame(data)


    dataset_folder = os.path.join(
        os.path.dirname(
            os.path.dirname(__file__)
        ),
        "dataset"
    )


    os.makedirs(
        dataset_folder,
        exist_ok=True
    )


    path = os.path.join(
        dataset_folder,
        "ev_charging_data.csv"
    )


    df.to_csv(
        path,
        index=False
    )


    print("======================")
    print("Dataset Created")
    print("Rows :",len(df))
    print("Saved :",path)
    print("======================")

    print(df.head())



if __name__ == "__main__":

    generate_dataset()