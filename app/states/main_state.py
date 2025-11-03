import reflex as rx

WEATHER_CODES = {
    0: {"description": "Clear sky", "icon": "sun"},
    1: {"description": "Mainly clear", "icon": "sun"},
    2: {"description": "Partly cloudy", "icon": "cloud-sun"},
    3: {"description": "Overcast", "icon": "cloud"},
    45: {"description": "Fog", "icon": "cloud-fog"},
    48: {"description": "Depositing rime fog", "icon": "cloud-fog"},
    51: {"description": "Drizzle: Light", "icon": "cloud-drizzle"},
    53: {"description": "Drizzle: Moderate", "icon": "cloud-drizzle"},
    55: {"description": "Drizzle: Dense", "icon": "cloud-drizzle"},
    56: {"description": "Freezing Drizzle: Light", "icon": "cloud-snow"},
    57: {"description": "Freezing Drizzle: Dense", "icon": "cloud-snow"},
    61: {"description": "Rain: Slight", "icon": "cloud-rain"},
    63: {"description": "Rain: Moderate", "icon": "cloud-rain-heavy"},
    65: {"description": "Rain: Heavy", "icon": "cloud-rain-heavy"},
    66: {"description": "Freezing Rain: Light", "icon": "cloud-snow"},
    67: {"description": "Freezing Rain: Heavy", "icon": "cloud-snow"},
    71: {"description": "Snow fall: Slight", "icon": "cloud-snow"},
    73: {"description": "Snow fall: Moderate", "icon": "cloud-snow"},
    75: {"description": "Snow fall: Heavy", "icon": "cloud-snow"},
    77: {"description": "Snow grains", "icon": "cloud-snow"},
    80: {"description": "Rain showers: Slight", "icon": "cloud-drizzle"},
    81: {"description": "Rain showers: Moderate", "icon": "cloud-drizzle"},
    82: {"description": "Rain showers: Violent", "icon": "cloud-drizzle"},
    85: {"description": "Snow showers: Slight", "icon": "cloud-snow"},
    86: {"description": "Snow showers: Heavy", "icon": "cloud-snow"},
    95: {"description": "Thunderstorm: Slight or moderate", "icon": "cloud-lightning"},
    96: {"description": "Thunderstorm with slight hail", "icon": "cloud-hail"},
    99: {"description": "Thunderstorm with heavy hail", "icon": "cloud-hail"},
}


def get_weather_icon(weather_code: rx.Var[int]) -> rx.Var[str]:
    return rx.Var.create(WEATHER_CODES).get(weather_code.to_string(), {"icon": "sun"})[
        "icon"
    ]


def get_weather_description(weather_code: rx.Var[int]) -> rx.Var[str]:
    return rx.Var.create(WEATHER_CODES).get(
        weather_code.to_string(), {"description": "Clear"}
    )["description"]