import reflex as rx
from typing import TypedDict


class SensorReading(TypedDict):
    value: float
    unit: str


class Sensor(TypedDict):
    id: str
    type: str
    location: str
    status: str
    last_reading: SensorReading


class SensorState(rx.State):
    """State for managing IoT sensors."""

    sensors: list[Sensor] = [
        {
            "id": "#S001",
            "type": "Soil Moisture",
            "location": "Zone A-1",
            "status": "Online",
            "last_reading": {"value": 45.2, "unit": "%"},
        },
        {
            "id": "#S002",
            "type": "Temperature",
            "location": "Zone A-2",
            "status": "Online",
            "last_reading": {"value": 31.5, "unit": "°C"},
        },
        {
            "id": "#S003",
            "type": "Humidity",
            "location": "Zone B-1",
            "status": "Warning",
            "last_reading": {"value": 88.0, "unit": "%"},
        },
        {
            "id": "#S004",
            "type": "Water Level",
            "location": "Main Reservoir",
            "status": "Offline",
            "last_reading": {"value": 78.0, "unit": "%"},
        },
        {
            "id": "#S005",
            "type": "Soil Moisture",
            "location": "Zone C-1",
            "status": "Online",
            "last_reading": {"value": 52.8, "unit": "%"},
        },
    ]