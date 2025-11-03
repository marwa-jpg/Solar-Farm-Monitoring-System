import reflex as rx
from typing import TypedDict, Literal
import datetime


class Alert(TypedDict):
    id: str
    severity: Literal["Critical", "Warning", "Info"]
    sensor_id: str
    message: str
    timestamp: str
    status: Literal["Active", "Acknowledged", "Resolved"]


class AlertRule(TypedDict):
    id: str
    sensor_type: str
    condition: Literal["above", "below"]
    threshold: float
    severity: Literal["Critical", "Warning", "Info"]
    enabled: bool


class NotificationPreferences(TypedDict):
    quiet_hours_start: str
    quiet_hours_end: str
    channels: dict[str, bool]
    min_severity: Literal["Critical", "Warning", "Info"]


class AlertState(rx.State):
    """State for managing alerts."""

    alerts: list[Alert] = [
        {
            "id": "#A001",
            "severity": "Critical",
            "sensor_id": "#S004",
            "message": "Water level below 20% in Main Reservoir",
            "timestamp": "2024-07-21 14:30:15",
            "status": "Active",
        },
        {
            "id": "#A002",
            "severity": "Warning",
            "sensor_id": "#S003",
            "message": "High humidity detected in Zone B-1",
            "timestamp": "2024-07-21 14:25:10",
            "status": "Active",
        },
        {
            "id": "#A003",
            "severity": "Info",
            "sensor_id": "#S002",
            "message": "Sensor battery is at 30%",
            "timestamp": "2024-07-21 12:05:00",
            "status": "Acknowledged",
        },
        {
            "id": "#A004",
            "severity": "Critical",
            "sensor_id": "#S004",
            "message": "Sensor has been offline for 30 minutes",
            "timestamp": "2024-07-21 11:45:22",
            "status": "Resolved",
        },
    ]
    alert_rules: list[AlertRule] = [
        {
            "id": "#R001",
            "sensor_type": "Soil Moisture",
            "condition": "below",
            "threshold": 20.0,
            "severity": "Critical",
            "enabled": True,
        },
        {
            "id": "#R002",
            "sensor_type": "Temperature",
            "condition": "above",
            "threshold": 45.0,
            "severity": "Warning",
            "enabled": True,
        },
    ]
    notification_preferences: NotificationPreferences = {
        "quiet_hours_start": "23:00",
        "quiet_hours_end": "06:00",
        "channels": {"email": True, "sms": False, "in_app": True},
        "min_severity": "Info",
    }
    active_tab: str = "Active Alerts"

    @rx.var
    def active_alerts(self) -> list[Alert]:
        return [alert for alert in self.alerts if alert["status"] == "Active"]

    @rx.var
    def active_alerts_count(self) -> int:
        return len(self.active_alerts)

    @rx.var
    def critical_alerts_count(self) -> int:
        return len([a for a in self.active_alerts if a["severity"] == "Critical"])

    @rx.var
    def warning_alerts_count(self) -> int:
        return len([a for a in self.active_alerts if a["severity"] == "Warning"])

    @rx.var
    def resolved_today_count(self) -> int:
        today = datetime.date.today().strftime("%Y-%m-%d")
        return len(
            [
                a
                for a in self.alerts
                if a["status"] == "Resolved" and a["timestamp"].startswith(today)
            ]
        )

    @rx.var
    def filtered_alerts(self) -> list[Alert]:
        if self.active_tab == "Active Alerts":
            return [a for a in self.alerts if a["status"] != "Resolved"]
        return self.alerts

    @rx.event
    def acknowledge_alert(self, alert_id: str):
        for i, alert in enumerate(self.alerts):
            if alert["id"] == alert_id:
                self.alerts[i]["status"] = "Acknowledged"
                break

    @rx.event
    def resolve_alert(self, alert_id: str):
        for i, alert in enumerate(self.alerts):
            if alert["id"] == alert_id:
                self.alerts[i]["status"] = "Resolved"
                break

    @rx.event
    def toggle_alert_rule(self, rule_id: str):
        for i, rule in enumerate(self.alert_rules):
            if rule["id"] == rule_id:
                self.alert_rules[i]["enabled"] = not self.alert_rules[i]["enabled"]
                break

    @rx.event
    def update_notification_preferences(self, form_data: dict):
        self.notification_preferences["quiet_hours_start"] = form_data.get(
            "quiet_hours_start", self.notification_preferences["quiet_hours_start"]
        )
        self.notification_preferences["quiet_hours_end"] = form_data.get(
            "quiet_hours_end", self.notification_preferences["quiet_hours_end"]
        )
        self.notification_preferences["channels"]["email"] = form_data.get(
            "email", self.notification_preferences["channels"]["email"]
        )
        self.notification_preferences["channels"]["sms"] = form_data.get(
            "sms", self.notification_preferences["channels"]["sms"]
        )
        self.notification_preferences["channels"]["in_app"] = form_data.get(
            "in_app", self.notification_preferences["channels"]["in_app"]
        )
        self.notification_preferences["min_severity"] = form_data.get(
            "min_severity", self.notification_preferences["min_severity"]
        )
        yield rx.toast("Notification preferences updated!")

    @rx.event
    def create_alert_rule(self, form_data: dict):
        new_rule = {
            "id": f"#R{len(self.alert_rules) + 1:03d}",
            "sensor_type": form_data["sensor_type"],
            "condition": form_data["condition"],
            "threshold": float(form_data["threshold"]),
            "severity": form_data["severity"],
            "enabled": True,
        }
        self.alert_rules.append(new_rule)
        yield rx.toast(f"Alert rule '{new_rule['id']}' created successfully.")

    @rx.event
    def evaluate_sensor_reading(self, reading: dict):
        new_alerts = []
        for rule in self.alert_rules:
            if rule["enabled"] and rule["sensor_type"] == reading["sensor_type"]:
                is_duplicate = any(
                    (
                        a["sensor_id"] == reading["sensor_id"]
                        and a["status"] == "Active"
                        and (rule["condition"] in a["message"])
                        for a in self.active_alerts
                    )
                )
                if is_duplicate:
                    continue
                triggered = False
                if (
                    rule["condition"] == "above"
                    and reading["value"] > rule["threshold"]
                ):
                    triggered = True
                elif (
                    rule["condition"] == "below"
                    and reading["value"] < rule["threshold"]
                ):
                    triggered = True
                if triggered:
                    new_alert = {
                        "id": f"#A{len(self.alerts) + len(new_alerts) + 1:03d}",
                        "severity": rule["severity"],
                        "sensor_id": reading["sensor_id"],
                        "message": f"{reading['sensor_type']} reading of {reading['value']} triggered {rule['condition']} {rule['threshold']} rule in {reading['location']}",
                        "timestamp": datetime.datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        "status": "Active",
                    }
                    new_alerts.append(new_alert)
        if new_alerts:
            self.alerts = new_alerts + self.alerts