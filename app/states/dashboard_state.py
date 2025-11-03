import reflex as rx


class DashboardState(rx.State):
    """State for the main dashboard."""

    active_sensors: int = 142
    water_level: int = 78
    system_health: str = "Good"
    current_temperature: int = 32
    recent_activities: list[dict] = [
        {"message": "Irrigation cycle started for Zone A.", "time": "2m ago"},
        {"message": "Sensor #12 reported high temperature.", "time": "15m ago"},
        {"message": "User 'John Farmer' logged in.", "time": "1h ago"},
        {"message": "System maintenance scheduled for tomorrow.", "time": "3h ago"},
        {"message": "New sensor #142 added to Zone C.", "time": "5h ago"},
    ]