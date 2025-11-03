import reflex as rx
from app.states.auth_state import AuthState, require_login
from app.components.sidebar import sidebar
from app.components.dashboard_header import dashboard_header
from app.components.metric_card import metric_card
from app.states.dashboard_state import DashboardState


def index() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Turkana Solar Farm Monitoring",
                    class_name="text-4xl font-bold font-['Raleway'] text-gray-800",
                ),
                rx.el.p(
                    "Login to access your dashboard.",
                    class_name="text-gray-500 font-['Inter']",
                ),
                class_name="text-center space-y-2",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label(
                        "Email",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        type="email",
                        name="email",
                        placeholder="m@example.com",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.el.div(
                    rx.el.label(
                        "Password",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        type="password",
                        name="password",
                        placeholder="••••••••",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.cond(
                    AuthState.login_error != "",
                    rx.el.div(
                        rx.icon(tag="flag_triangle_right", class_name="h-4 w-4 mr-2"),
                        rx.el.p(AuthState.login_error, class_name="text-sm"),
                        class_name="flex items-center bg-red-100 text-red-600 p-2 rounded-md text-sm mt-2",
                    ),
                    None,
                ),
                rx.el.button(
                    "Login",
                    type="submit",
                    class_name="w-full bg-sky-500 text-white font-semibold py-2 rounded-md hover:bg-sky-600 transition-colors font-['Raleway'] mt-4",
                ),
                class_name="space-y-4",
                on_submit=AuthState.handle_login,
            ),
            rx.el.p(
                "Don't have an account? ",
                rx.el.a(
                    "Register here",
                    href="/register",
                    class_name="font-semibold text-sky-500 hover:underline",
                ),
                class_name="text-center text-sm text-gray-500 font-['Inter']",
            ),
            class_name="w-full max-w-md bg-white p-8 rounded-xl shadow-sm border border-gray-200 space-y-6",
        ),
        class_name="flex items-center justify-center min-h-screen bg-gray-50 font-['Inter']",
    )


@require_login
def dashboard() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            dashboard_header(),
            rx.el.main(
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            f"Welcome back, {AuthState.current_user['name']}!",
                            class_name="text-2xl font-bold text-gray-800 font-['Raleway']",
                        ),
                        rx.el.p(
                            "Here's an overview of your solar farm's performance.",
                            class_name="text-gray-500 font-['Inter']",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        metric_card(
                            "Active Sensors",
                            DashboardState.active_sensors.to_string(),
                            "activity",
                            "+5.2% from last month",
                        ),
                        metric_card(
                            "Water Level",
                            DashboardState.water_level.to_string() + "%",
                            "droplets",
                            "Stable",
                        ),
                        metric_card(
                            "System Health",
                            DashboardState.system_health,
                            "shield-check",
                            "All systems nominal",
                        ),
                        metric_card(
                            "Avg. Temperature",
                            DashboardState.current_temperature.to_string() + "°C",
                            "thermometer-sun",
                            "Within optimal range",
                        ),
                        class_name="grid gap-6 md:grid-cols-2 lg:grid-cols-4",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "Recent Alerts",
                                class_name="text-xl font-semibold text-gray-800",
                            ),
                            rx.el.a(
                                "View All",
                                href="/alerts",
                                class_name="text-sm font-medium text-sky-600 hover:underline",
                            ),
                            class_name="flex justify-between items-center mb-4",
                        ),
                        rx.el.div(
                            rx.foreach(
                                AlertState.alerts[:5],
                                lambda alert: rx.el.div(
                                    rx.el.div(
                                        rx.icon(
                                            rx.cond(
                                                alert["severity"] == "Critical",
                                                "siren",
                                                rx.cond(
                                                    alert["severity"] == "Warning",
                                                    "triangle-alert",
                                                    "info",
                                                ),
                                            ),
                                            class_name=rx.cond(
                                                alert["severity"] == "Critical",
                                                "h-5 w-5 text-red-500",
                                                rx.cond(
                                                    alert["severity"] == "Warning",
                                                    "h-5 w-5 text-yellow-500",
                                                    "h-5 w-5 text-blue-500",
                                                ),
                                            ),
                                        ),
                                        rx.el.div(
                                            rx.el.p(
                                                alert["message"],
                                                class_name="font-medium text-gray-700 text-sm",
                                            ),
                                            rx.el.p(
                                                alert["timestamp"],
                                                class_name="text-xs text-gray-500",
                                            ),
                                            class_name="flex-1",
                                        ),
                                    ),
                                    rx.el.span(
                                        alert["status"],
                                        class_name=rx.cond(
                                            alert["status"] == "Active",
                                            "text-xs font-semibold text-red-600",
                                            rx.cond(
                                                alert["status"] == "Acknowledged",
                                                "text-xs font-semibold text-yellow-600",
                                                "text-xs font-semibold text-green-600",
                                            ),
                                        ),
                                    ),
                                    class_name="flex items-center justify-between p-3 rounded-lg hover:bg-gray-50",
                                ),
                            ),
                            class_name="space-y-2",
                        ),
                        class_name="rounded-xl border bg-white p-6 shadow-sm mt-6",
                    ),
                ),
                class_name="flex-1 p-6 lg:p-8",
            ),
            class_name="flex flex-col flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-50/50",
    )


def register() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Create an Account",
                    class_name="text-4xl font-bold font-['Raleway'] text-gray-800",
                ),
                rx.el.p(
                    "Join the Turkana Solar Farm project.",
                    class_name="text-gray-500 font-['Inter']",
                ),
                class_name="text-center space-y-2",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label(
                        "Full Name",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        name="name",
                        placeholder="John Doe",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.el.div(
                    rx.el.label(
                        "Email",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        type="email",
                        name="email",
                        placeholder="m@example.com",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.el.div(
                    rx.el.label(
                        "Password",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        type="password",
                        name="password",
                        placeholder="••••••••",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.el.div(
                    rx.el.label(
                        "Confirm Password",
                        class_name="text-sm font-medium text-gray-600 font-['Inter']",
                    ),
                    rx.el.input(
                        type="password",
                        name="confirm_password",
                        placeholder="••••••••",
                        required=True,
                        class_name="w-full px-4 py-2 mt-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-sky-500 font-['Inter']",
                    ),
                ),
                rx.cond(
                    AuthState.registration_error != "",
                    rx.el.div(
                        rx.icon(tag="flag_triangle_right", class_name="h-4 w-4 mr-2"),
                        rx.el.p(AuthState.registration_error, class_name="text-sm"),
                        class_name="flex items-center bg-red-100 text-red-600 p-2 rounded-md text-sm mt-2",
                    ),
                    None,
                ),
                rx.cond(
                    AuthState.registration_success,
                    rx.el.div(
                        rx.icon(tag="check_check", class_name="h-4 w-4 mr-2"),
                        rx.el.p(
                            "Registration successful! You can now log in.",
                            class_name="text-sm",
                        ),
                        class_name="flex items-center bg-green-100 text-green-600 p-2 rounded-md text-sm mt-2",
                    ),
                    None,
                ),
                rx.el.button(
                    "Create Account",
                    type="submit",
                    class_name="w-full bg-sky-500 text-white font-semibold py-2 rounded-md hover:bg-sky-600 transition-colors font-['Raleway'] mt-4",
                ),
                class_name="space-y-4",
                on_submit=AuthState.handle_register,
            ),
            rx.el.p(
                "Already have an account? ",
                rx.el.a(
                    "Log in",
                    href="/",
                    class_name="font-semibold text-sky-500 hover:underline",
                ),
                class_name="text-center text-sm text-gray-500 font-['Inter']",
            ),
            class_name="w-full max-w-md bg-white p-8 rounded-xl shadow-sm border border-gray-200 space-y-6",
        ),
        class_name="flex items-center justify-center min-h-screen bg-gray-50 font-['Inter']",
    )


from app.states.sensor_state import SensorState
from app.states.alert_state import AlertState
from app.states.weather_state import WeatherState


def alerts_table() -> rx.Component:
    return rx.el.div(
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th("ID", class_name="px-4 py-2 text-left"),
                    rx.el.th("Severity", class_name="px-4 py-2 text-left"),
                    rx.el.th("Message", class_name="px-4 py-2 text-left"),
                    rx.el.th("Timestamp", class_name="px-4 py-2 text-left"),
                    rx.el.th("Status", class_name="px-4 py-2 text-left"),
                    rx.el.th("Actions", class_name="px-4 py-2 text-right"),
                ),
                class_name="bg-gray-50",
            ),
            rx.el.tbody(
                rx.foreach(
                    AlertState.filtered_alerts,
                    lambda alert: rx.el.tr(
                        rx.el.td(
                            alert["id"],
                            class_name="px-4 py-2 border-b font-mono text-xs",
                        ),
                        rx.el.td(
                            rx.el.span(
                                alert["severity"],
                                class_name=rx.cond(
                                    alert["severity"] == "Critical",
                                    "px-2 py-1 text-xs font-semibold rounded-full bg-red-100 text-red-700 w-fit",
                                    rx.cond(
                                        alert["severity"] == "Warning",
                                        "px-2 py-1 text-xs font-semibold rounded-full bg-yellow-100 text-yellow-700 w-fit",
                                        "px-2 py-1 text-xs font-semibold rounded-full bg-blue-100 text-blue-700 w-fit",
                                    ),
                                ),
                            ),
                            class_name="px-4 py-2 border-b",
                        ),
                        rx.el.td(alert["message"], class_name="px-4 py-2 border-b"),
                        rx.el.td(alert["timestamp"], class_name="px-4 py-2 border-b"),
                        rx.el.td(
                            rx.el.div(
                                rx.cond(
                                    alert["status"] == "Active",
                                    rx.el.span(
                                        class_name="h-2 w-2 rounded-full bg-red-500"
                                    ),
                                    rx.cond(
                                        alert["status"] == "Acknowledged",
                                        rx.el.span(
                                            class_name="h-2 w-2 rounded-full bg-yellow-500"
                                        ),
                                        rx.el.span(
                                            class_name="h-2 w-2 rounded-full bg-green-500"
                                        ),
                                    ),
                                ),
                                rx.el.span(alert["status"]),
                                class_name="flex items-center gap-2",
                            ),
                            class_name="px-4 py-2 border-b",
                        ),
                        rx.el.td(
                            rx.el.div(
                                rx.el.button(
                                    "Ack",
                                    on_click=lambda: AlertState.acknowledge_alert(
                                        alert["id"]
                                    ),
                                    class_name="text-sky-600 hover:underline disabled:text-gray-400 disabled:no-underline",
                                    disabled=alert["status"] != "Active",
                                ),
                                rx.el.button(
                                    "Resolve",
                                    on_click=lambda: AlertState.resolve_alert(
                                        alert["id"]
                                    ),
                                    class_name="text-green-600 hover:underline disabled:text-gray-400 disabled:no-underline ml-2",
                                    disabled=alert["status"] == "Resolved",
                                ),
                                class_name="flex justify-end",
                            ),
                            class_name="px-4 py-2 border-b",
                        ),
                        class_name="hover:bg-gray-50",
                    ),
                )
            ),
            class_name="w-full table-auto text-sm text-gray-700",
        ),
        class_name="overflow-x-auto",
    )


def alert_rules_view() -> rx.Component:
    return rx.el.div(
        rx.el.h3("Configure Alert Rules", class_name="text-lg font-semibold mb-4"),
        rx.el.div(
            rx.foreach(
                AlertState.alert_rules,
                lambda rule: rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                f"{rule['sensor_type']} {rule['condition']} {rule['threshold']}",
                                class_name="font-semibold",
                            ),
                            rx.el.p(
                                f"Severity: {rule['severity']}", class_name="text-sm"
                            ),
                            class_name="flex-grow",
                        ),
                        rx.el.div(
                            rx.el.label(
                                rx.el.div(
                                    rx.el.input(
                                        type="checkbox",
                                        class_name="sr-only peer",
                                        checked=rule["enabled"],
                                        on_change=lambda _: AlertState.toggle_alert_rule(
                                            rule["id"]
                                        ),
                                    ),
                                    rx.el.div(
                                        class_name="w-11 h-6 bg-gray-200 rounded-full peer peer-focus:ring-4 peer-focus:ring-sky-300 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-sky-600"
                                    ),
                                ),
                                class_name="relative inline-flex items-center cursor-pointer",
                            )
                        ),
                    ),
                    class_name="flex justify-between items-center p-4 border rounded-lg mb-2",
                ),
            )
        ),
        class_name="space-y-4",
    )


def notification_settings_view() -> rx.Component:
    return rx.el.div(
        rx.el.h3("Notification Preferences", class_name="text-lg font-semibold mb-4"),
        rx.el.form(
            rx.el.div(
                rx.el.div(
                    rx.el.label("Quiet Hours Start", class_name="font-medium text-sm"),
                    rx.el.input(
                        name="quiet_hours_start",
                        type="time",
                        default_value=AlertState.notification_preferences[
                            "quiet_hours_start"
                        ],
                        class_name="w-full p-2 border rounded-md",
                    ),
                    class_name="flex-1",
                ),
                rx.el.div(
                    rx.el.label("Quiet Hours End", class_name="font-medium text-sm"),
                    rx.el.input(
                        name="quiet_hours_end",
                        type="time",
                        default_value=AlertState.notification_preferences[
                            "quiet_hours_end"
                        ],
                        class_name="w-full p-2 border rounded-md",
                    ),
                    class_name="flex-1",
                ),
                class_name="flex gap-4",
            ),
            rx.el.div(
                rx.el.label("Notification Channels", class_name="font-medium text-sm"),
                rx.el.div(
                    rx.el.label(
                        rx.el.input(
                            type="checkbox",
                            name="email",
                            checked=AlertState.notification_preferences["channels"][
                                "email"
                            ],
                        ),
                        " Email",
                        class_name="flex items-center gap-2",
                    ),
                    rx.el.label(
                        rx.el.input(
                            type="checkbox",
                            name="sms",
                            checked=AlertState.notification_preferences["channels"][
                                "sms"
                            ],
                        ),
                        " SMS",
                        class_name="flex items-center gap-2",
                    ),
                    rx.el.label(
                        rx.el.input(
                            type="checkbox",
                            name="in_app",
                            checked=AlertState.notification_preferences["channels"][
                                "in_app"
                            ],
                        ),
                        " In-App",
                        class_name="flex items-center gap-2",
                    ),
                    class_name="flex gap-4 mt-2",
                ),
            ),
            rx.el.div(
                rx.el.label("Minimum Severity", class_name="font-medium text-sm"),
                rx.el.select(
                    rx.el.option("Critical"),
                    rx.el.option("Warning"),
                    rx.el.option("Info"),
                    name="min_severity",
                    default_value=AlertState.notification_preferences["min_severity"],
                    class_name="w-full p-2 border rounded-md",
                ),
            ),
            rx.el.button(
                "Save Preferences",
                type="submit",
                class_name="bg-sky-500 text-white font-semibold py-2 px-4 rounded-md hover:bg-sky-600 transition-colors mt-4",
            ),
            on_submit=AlertState.update_notification_preferences,
            class_name="space-y-4",
        ),
        class_name="space-y-4",
    )


@require_login
def alerts() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            dashboard_header(),
            rx.el.main(
                rx.el.div(
                    rx.el.h2(
                        "Alerts Management",
                        class_name="text-2xl font-bold text-gray-800 font-['Raleway']",
                    ),
                    rx.el.p(
                        "Review and manage system alerts.",
                        class_name="text-gray-500 font-['Inter']",
                    ),
                    class_name="mb-6",
                ),
                rx.el.div(
                    metric_card(
                        "Active Alerts",
                        AlertState.active_alerts_count.to_string(),
                        "siren",
                        f"{AlertState.critical_alerts_count} Critical",
                    ),
                    metric_card(
                        "Critical Alerts",
                        AlertState.critical_alerts_count.to_string(),
                        "shield-alert",
                        "Require immediate attention",
                    ),
                    metric_card(
                        "Warnings",
                        AlertState.warning_alerts_count.to_string(),
                        "triangle-alert",
                        "Potential issues detected",
                    ),
                    metric_card(
                        "Resolved Today",
                        AlertState.resolved_today_count.to_string(),
                        "check-circle-2",
                        "Alerts resolved today",
                    ),
                    class_name="grid gap-6 md:grid-cols-2 lg:grid-cols-4 mb-6",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.button(
                            "Active Alerts",
                            on_click=lambda: AlertState.set_active_tab("Active Alerts"),
                            class_name=rx.cond(
                                AlertState.active_tab == "Active Alerts",
                                "px-4 py-2 font-semibold text-sky-600 border-b-2 border-sky-600",
                                "px-4 py-2 text-gray-500 hover:text-gray-700",
                            ),
                        ),
                        rx.el.button(
                            "Alert History",
                            on_click=lambda: AlertState.set_active_tab("Alert History"),
                            class_name=rx.cond(
                                AlertState.active_tab == "Alert History",
                                "px-4 py-2 font-semibold text-sky-600 border-b-2 border-sky-600",
                                "px-4 py-2 text-gray-500 hover:text-gray-700",
                            ),
                        ),
                        rx.el.button(
                            "Alert Rules",
                            on_click=lambda: AlertState.set_active_tab("Alert Rules"),
                            class_name=rx.cond(
                                AlertState.active_tab == "Alert Rules",
                                "px-4 py-2 font-semibold text-sky-600 border-b-2 border-sky-600",
                                "px-4 py-2 text-gray-500 hover:text-gray-700",
                            ),
                        ),
                        rx.el.button(
                            "Notification Settings",
                            on_click=lambda: AlertState.set_active_tab(
                                "Notification Settings"
                            ),
                            class_name=rx.cond(
                                AlertState.active_tab == "Notification Settings",
                                "px-4 py-2 font-semibold text-sky-600 border-b-2 border-sky-600",
                                "px-4 py-2 text-gray-500 hover:text-gray-700",
                            ),
                        ),
                        class_name="flex border-b",
                    ),
                    rx.el.div(
                        rx.match(
                            AlertState.active_tab,
                            ("Active Alerts", alerts_table()),
                            ("Alert History", alerts_table()),
                            ("Alert Rules", alert_rules_view()),
                            ("Notification Settings", notification_settings_view()),
                        ),
                        class_name="p-4 bg-white rounded-b-xl border border-t-0",
                    ),
                    class_name="font-['Inter']",
                ),
                class_name="p-6 lg:p-8 space-y-6",
            ),
            class_name="flex flex-col flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-50/50",
    )


from app.states.main_state import get_weather_icon, get_weather_description


@require_login
def weather() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            dashboard_header(),
            rx.el.main(
                rx.el.div(
                    rx.el.h2(
                        "Weather Forecast",
                        class_name="text-2xl font-bold text-gray-800 font-['Raleway']",
                    ),
                    rx.el.p(
                        f"Current forecast for Turkana, Kenya ({WeatherState.latitude.to_string()}°N, {WeatherState.longitude.to_string()}°E)",
                        class_name="text-gray-500 font-['Inter']",
                    ),
                    class_name="mb-6",
                ),
                rx.cond(
                    WeatherState.is_loading,
                    rx.el.div(
                        rx.el.div(
                            class_name="animate-pulse bg-gray-200 h-48 rounded-xl"
                        ),
                        rx.el.div(
                            class_name="animate-pulse bg-gray-200 h-32 rounded-xl mt-6"
                        ),
                        rx.el.div(
                            class_name="animate-pulse bg-gray-200 h-64 rounded-xl mt-6"
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "Current Conditions",
                                class_name="text-xl font-semibold mb-4 text-gray-800",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.icon(
                                        get_weather_icon(
                                            WeatherState.current_weather["weather_code"]
                                        ),
                                        class_name="h-20 w-20 text-sky-500",
                                    ),
                                    rx.el.div(
                                        rx.el.p(
                                            f"{WeatherState.current_weather['temperature_2m'].to_string()}°C",
                                            class_name="text-5xl font-bold text-gray-800",
                                        ),
                                        rx.el.p(
                                            get_weather_description(
                                                WeatherState.current_weather[
                                                    "weather_code"
                                                ]
                                            ),
                                            class_name="text-lg text-gray-600",
                                        ),
                                        class_name="ml-6",
                                    ),
                                    class_name="flex items-center",
                                ),
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.p(
                                            "Feels Like",
                                            class_name="text-sm text-gray-500",
                                        ),
                                        rx.el.p(
                                            f"{WeatherState.current_weather['apparent_temperature'].to_string()}°C",
                                            class_name="font-semibold",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.p(
                                            "Humidity",
                                            class_name="text-sm text-gray-500",
                                        ),
                                        rx.el.p(
                                            f"{WeatherState.current_weather['relative_humidity_2m'].to_string()}%"
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.p(
                                            "Wind", class_name="text-sm text-gray-500"
                                        ),
                                        rx.el.p(
                                            f"{WeatherState.current_weather['wind_speed_10m'].to_string()} km/h"
                                        ),
                                    ),
                                    class_name="grid grid-cols-3 gap-4 text-center text-gray-700",
                                ),
                                class_name="flex flex-col md:flex-row justify-between items-center p-6 bg-white rounded-xl border shadow-sm",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "Next 24 Hours",
                                class_name="text-xl font-semibold mb-4 text-gray-800",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    WeatherState.hourly_forecast,
                                    lambda hour: rx.el.div(
                                        rx.el.p(
                                            hour["time"],
                                            class_name="text-sm font-medium",
                                        ),
                                        rx.icon(
                                            get_weather_icon(hour["weather_code"]),
                                            class_name="h-8 w-8 text-sky-500 my-2",
                                        ),
                                        rx.el.p(
                                            f"{hour['temp'].to_string()}°C",
                                            class_name="font-semibold",
                                        ),
                                        rx.el.div(
                                            rx.icon(
                                                "droplet",
                                                class_name="h-3 w-3 text-blue-400",
                                            ),
                                            rx.el.p(
                                                f"{hour['precip_prob'].to_string()}%",
                                                class_name="text-xs",
                                            ),
                                            class_name="flex items-center text-gray-500 mt-1",
                                        ),
                                        class_name="flex flex-col items-center p-3 bg-gray-50 rounded-lg",
                                    ),
                                ),
                                class_name="grid grid-cols-4 sm:grid-cols-6 md:grid-cols-8 lg:grid-cols-12 gap-2 text-center",
                            ),
                            class_name="p-6 bg-white rounded-xl border shadow-sm mb-6",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "7-Day Forecast",
                                class_name="text-xl font-semibold mb-4 text-gray-800",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    WeatherState.daily_forecast,
                                    lambda day: rx.el.div(
                                        rx.el.p(
                                            day["time"].to_string().split("T")[0],
                                            class_name="font-semibold",
                                        ),
                                        rx.icon(
                                            get_weather_icon(day["weather_code"]),
                                            class_name="h-10 w-10 text-sky-500 my-2",
                                        ),
                                        rx.el.div(
                                            rx.el.p(
                                                f"{day['temp_max'].to_string()}°",
                                                class_name="font-bold text-lg",
                                            ),
                                            rx.el.p(
                                                f"{day['temp_min'].to_string()}°",
                                                class_name="text-gray-500",
                                            ),
                                            class_name="flex gap-2 items-baseline",
                                        ),
                                        rx.el.div(
                                            rx.icon(
                                                "umbrella",
                                                class_name="h-4 w-4 text-blue-500",
                                            ),
                                            rx.el.p(
                                                f"{day['precip_prob'].to_string()}%",
                                                class_name="text-sm text-gray-600",
                                            ),
                                            class_name="flex items-center gap-1 mt-2",
                                        ),
                                        class_name="flex flex-col items-center p-4 border rounded-lg hover:bg-gray-50",
                                    ),
                                ),
                                class_name="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-7 gap-4 text-center text-gray-700",
                            ),
                            class_name="p-6 bg-white rounded-xl border shadow-sm",
                        ),
                    ),
                ),
                class_name="p-6 lg:p-8 space-y-6",
                on_mount=WeatherState.get_weather_data,
            ),
            class_name="flex flex-col flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-50/50 font-['Inter']",
    )


@require_login
def profile() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            dashboard_header(),
            rx.el.main(
                rx.el.div(
                    rx.el.h2(
                        "User Profile",
                        class_name="text-2xl font-bold text-gray-800 font-['Raleway']",
                    ),
                    rx.el.p(
                        "Manage your account settings and preferences.",
                        class_name="text-gray-500 font-['Inter']",
                    ),
                ),
                class_name="p-6 lg:p-8 space-y-6",
            ),
            class_name="flex flex-col flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-50/50",
    )


@require_login
def sensors() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            dashboard_header(),
            rx.el.main(
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "Sensor Management",
                            class_name="text-2xl font-bold text-gray-800 font-['Raleway']",
                        ),
                        rx.el.p(
                            "Monitor and manage all IoT sensors across the farm.",
                            class_name="text-gray-500 font-['Inter']",
                        ),
                    ),
                    rx.el.button(
                        rx.icon(tag="plus", class_name="h-4 w-4 mr-2"),
                        "Add Sensor",
                        class_name="flex items-center bg-sky-500 text-white font-semibold py-2 px-4 rounded-md hover:bg-sky-600 transition-colors",
                    ),
                    class_name="flex justify-between items-center mb-6",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th("ID", class_name="px-4 py-2 text-left"),
                                    rx.el.th("Type", class_name="px-4 py-2 text-left"),
                                    rx.el.th(
                                        "Location", class_name="px-4 py-2 text-left"
                                    ),
                                    rx.el.th(
                                        "Status", class_name="px-4 py-2 text-left"
                                    ),
                                    rx.el.th(
                                        "Last Reading", class_name="px-4 py-2 text-left"
                                    ),
                                    rx.el.th(
                                        "Actions", class_name="px-4 py-2 text-right"
                                    ),
                                ),
                                class_name="bg-gray-50",
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    SensorState.sensors,
                                    lambda sensor: rx.el.tr(
                                        rx.el.td(
                                            sensor["id"],
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        rx.el.td(
                                            sensor["type"],
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        rx.el.td(
                                            sensor["location"],
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        rx.el.td(
                                            rx.el.div(
                                                rx.cond(
                                                    sensor["status"] == "Online",
                                                    rx.el.span(
                                                        "",
                                                        class_name="h-2 w-2 rounded-full bg-green-500",
                                                    ),
                                                    rx.cond(
                                                        sensor["status"] == "Offline",
                                                        rx.el.span(
                                                            "",
                                                            class_name="h-2 w-2 rounded-full bg-red-500",
                                                        ),
                                                        rx.el.span(
                                                            "",
                                                            class_name="h-2 w-2 rounded-full bg-yellow-500",
                                                        ),
                                                    ),
                                                ),
                                                rx.el.span(sensor["status"]),
                                                class_name="flex items-center gap-2",
                                            ),
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        rx.el.td(
                                            f"{sensor['last_reading']['value']} {sensor['last_reading']['unit']}",
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        rx.el.td(
                                            rx.el.div(
                                                rx.el.button(
                                                    "Edit",
                                                    class_name="text-sky-600 hover:underline",
                                                ),
                                                rx.el.button(
                                                    "Delete",
                                                    class_name="text-red-600 hover:underline",
                                                ),
                                                class_name="flex gap-2 justify-end",
                                            ),
                                            class_name="px-4 py-2 border-b",
                                        ),
                                        class_name="hover:bg-gray-50",
                                    ),
                                )
                            ),
                            class_name="w-full table-auto text-sm text-gray-700 font-['Inter']",
                        ),
                        class_name="rounded-xl border bg-white shadow-sm overflow-hidden",
                    )
                ),
                class_name="p-6 lg:p-8 space-y-6",
            ),
            class_name="flex flex-col flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-50/50",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap",
            rel="stylesheet",
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(dashboard)
app.add_page(register)
app.add_page(profile)
app.add_page(sensors)
app.add_page(alerts)
app.add_page(weather)