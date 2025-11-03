import reflex as rx
from app.states.auth_state import AuthState
from app.states.alert_state import AlertState


def nav_item(text: str, icon: str, href: str, is_active: rx.Var[bool]) -> rx.Component:
    return rx.el.a(
        rx.icon(tag=icon, class_name="h-5 w-5"),
        rx.el.span(text, class_name="font-medium"),
        href=href,
        class_name=rx.cond(
            is_active,
            "flex items-center gap-3 rounded-lg bg-sky-100 px-3 py-2 text-sky-600 transition-all hover:text-sky-600",
            "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-500 transition-all hover:text-gray-900",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.a(
                        rx.icon(tag="sun", class_name="h-8 w-8 text-sky-500"),
                        href="/dashboard",
                        class_name="flex items-center gap-2 font-['Raleway'] font-bold text-xl text-gray-800",
                    ),
                    rx.el.span(
                        "Turkana Solar",
                        class_name="font-['Raleway'] font-bold text-xl text-gray-800",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="flex h-20 items-center justify-center border-b px-6",
            ),
            rx.el.nav(
                nav_item(
                    "Dashboard",
                    "layout-dashboard",
                    "/dashboard",
                    AuthState.router.page.path == "/dashboard/",
                ),
                nav_item(
                    "Sensors",
                    "thermometer",
                    "/sensors",
                    AuthState.router.page.path == "/sensors/",
                ),
                rx.el.a(
                    rx.icon(tag="flag_triangle_right", class_name="h-5 w-5"),
                    rx.el.span("Alerts", class_name="font-medium"),
                    rx.cond(
                        AlertState.active_alerts_count > 0,
                        rx.el.span(
                            AlertState.active_alerts_count.to_string(),
                            class_name="ml-auto flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-red-100 text-xs font-medium text-red-600",
                        ),
                        None,
                    ),
                    href="/alerts",
                    class_name=rx.cond(
                        AuthState.router.page.path == "/alerts/",
                        "flex items-center gap-3 rounded-lg bg-sky-100 px-3 py-2 text-sky-600 transition-all hover:text-sky-600",
                        "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-500 transition-all hover:text-gray-900",
                    ),
                ),
                nav_item(
                    "Weather",
                    "cloud-sun",
                    "/weather",
                    AuthState.router.page.path == "/weather/",
                ),
                nav_item(
                    "Irrigation",
                    "droplets",
                    "#",
                    AuthState.router.page.path == "/irrigation/",
                ),
                nav_item(
                    "Reports",
                    "bar-chart-3",
                    "#",
                    AuthState.router.page.path == "/reports/",
                ),
                class_name="flex-1 space-y-2 p-4 font-['Inter'] text-sm",
            ),
        ),
        class_name="hidden w-64 flex-col border-r bg-white lg:flex",
    )