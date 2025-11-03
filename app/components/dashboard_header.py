import reflex as rx
from app.states.auth_state import AuthState


def profile_dropdown() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.el.div(
                rx.image(
                    src=f"https://api.dicebear.com/9.x/initials/svg?seed={AuthState.current_user['name']}",
                    class_name="h-8 w-8 rounded-full border-2 border-white",
                ),
                rx.el.span(
                    AuthState.current_user["name"], class_name="hidden md:block"
                ),
                rx.icon(tag="chevron-down", class_name="hidden md:block h-4 w-4"),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center gap-2 p-2 rounded-md hover:bg-gray-100",
        ),
        class_name="relative",
    )


def dashboard_header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.button(
                rx.icon(tag="menu", class_name="h-6 w-6"), class_name="lg:hidden"
            ),
            class_name="flex items-center gap-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon(tag="bell", class_name="h-5 w-5"),
                class_name="p-2 rounded-full hover:bg-gray-100",
            ),
            rx.el.a(profile_dropdown(), href="/profile"),
            rx.el.button(
                rx.icon(tag="log-out", class_name="h-5 w-5"),
                on_click=AuthState.handle_logout,
                class_name="p-2 rounded-full hover:bg-gray-100 text-gray-600",
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="flex h-16 items-center justify-between border-b bg-white px-6 sticky top-0 z-10",
    )