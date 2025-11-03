import reflex as rx
import httpx
from typing import TypedDict
import datetime
import logging


class CurrentWeather(TypedDict):
    time: str
    interval: int
    temperature_2m: float
    relative_humidity_2m: int
    apparent_temperature: float
    precipitation: float
    weather_code: int
    wind_speed_10m: float


class DailyForecastItem(TypedDict):
    time: datetime.date
    weather_code: int
    temp_max: float
    temp_min: float
    precip_sum: float
    precip_prob: int
    sunrise: str
    sunset: str


class HourlyForecastItem(TypedDict):
    time: str
    temp: float
    precip_prob: int
    weather_code: int


class WeatherState(rx.State):
    """State for managing weather data."""

    is_loading: bool = True
    current_weather: CurrentWeather = {
        "time": "",
        "interval": 0,
        "temperature_2m": 0.0,
        "relative_humidity_2m": 0,
        "apparent_temperature": 0.0,
        "precipitation": 0.0,
        "weather_code": 0,
        "wind_speed_10m": 0.0,
    }
    daily_forecast: list[DailyForecastItem] = []
    hourly_forecast: list[HourlyForecastItem] = []
    latitude: float = 3.12
    longitude: float = 35.94

    @rx.event(background=True)
    async def get_weather_data(self):
        """Fetches weather data from the Open-Meteo API."""
        async with self:
            self.is_loading = True
        url = f"https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
            "hourly": "temperature_2m,precipitation_probability,weather_code",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,sunrise,sunset",
            "timezone": "Africa/Nairobi",
            "forecast_days": 7,
        }
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
            async with self:
                self.current_weather = data["current"]
                daily_data = data["daily"]
                self.daily_forecast = []
                for i in range(len(daily_data["time"])):
                    self.daily_forecast.append(
                        {
                            "time": datetime.datetime.fromisoformat(
                                daily_data["time"][i]
                            ).date(),
                            "weather_code": daily_data["weather_code"][i],
                            "temp_max": daily_data["temperature_2m_max"][i],
                            "temp_min": daily_data["temperature_2m_min"][i],
                            "precip_sum": daily_data["precipitation_sum"][i],
                            "precip_prob": daily_data["precipitation_probability_max"][
                                i
                            ],
                            "sunrise": daily_data["sunrise"][i].split("T")[1],
                            "sunset": daily_data["sunset"][i].split("T")[1],
                        }
                    )
                hourly_data = data["hourly"]
                self.hourly_forecast = []
                now = datetime.datetime.now(datetime.timezone.utc)
                for i in range(len(hourly_data["time"])):
                    hour_time = datetime.datetime.fromisoformat(hourly_data["time"][i])
                    if len(self.hourly_forecast) < 24:
                        self.hourly_forecast.append(
                            {
                                "time": hourly_data["time"][i].split("T")[1],
                                "temp": hourly_data["temperature_2m"][i],
                                "precip_prob": hourly_data["precipitation_probability"][
                                    i
                                ],
                                "weather_code": hourly_data["weather_code"][i],
                            }
                        )
                self.is_loading = False
        except httpx.HTTPStatusError as e:
            logging.exception(f"HTTP error occurred: {e}")
            async with self:
                self.is_loading = False