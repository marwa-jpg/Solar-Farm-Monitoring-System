import reflex as rx
import functools
from typing import Any, Callable


class AuthState(rx.State):
    """Authentication state for the application."""

    is_authenticated: bool = False
    current_user: dict = {}
    token: str = ""
    login_error: str = ""
    registration_error: str = ""
    registration_success: bool = False
    register_role: str = "Farmer"
    registration_error: str = ""
    registration_success: bool = False
    _users: dict[str, dict] = {
        "admin@example.com": {
            "id": "1",
            "name": "Admin User",
            "email": "admin@example.com",
            "password_hash": "admin123",
            "role": "Admin",
        }
    }

    @rx.event
    def handle_login(self, form_data: dict):
        """Handles the login form submission."""
        self.login_error = ""
        email = form_data.get("email", "").lower().strip()
        password = form_data.get("password", "")
        if not email or not password:
            self.login_error = "Email and password are required."
            return
        user = self._users.get(email)
        if user and user["password_hash"] == password:
            self.is_authenticated = True
            self.current_user = user
            self.token = f"fake-jwt-token-for-{user['id']}"
            return rx.redirect("/dashboard")
        else:
            self.login_error = "Invalid email or password."

    @rx.event
    def handle_register(self, form_data: dict):
        """Handles the registration form submission."""
        self.registration_error = ""
        self.registration_success = False
        name = form_data.get("name", "")
        email = form_data.get("email", "").lower().strip()
        password = form_data.get("password", "")
        confirm_password = form_data.get("confirm_password", "")
        if not all([name, email, password, confirm_password]):
            self.registration_error = "All fields are required."
            return
        if password != confirm_password:
            self.registration_error = "Passwords do not match."
            return
        if email in self._users:
            self.registration_error = "Email already exists."
            return
        new_user_id = str(len(self._users) + 1)
        new_user = {
            "id": new_user_id,
            "name": name,
            "email": email,
            "password_hash": password,
            "role": self.register_role,
        }
        self._users[email] = new_user
        self.registration_success = True
        self.registration_error = ""

    @rx.event
    def handle_logout(self):
        """Logs the user out."""
        self.is_authenticated = False
        self.current_user = {}
        self.token = ""
        return rx.redirect("/")

    @rx.event
    def check_auth(self):
        """Check if the user is authenticated and redirect if not."""
        if not self.is_authenticated:
            return rx.redirect("/")


def require_login(page: Callable) -> Callable:
    """A decorator to protect pages that require authentication."""

    @functools.wraps(page)
    def page_with_auth_check(*args, **kwargs) -> rx.Component:
        return rx.fragment(
            rx.cond(
                AuthState.is_authenticated,
                page(*args, **kwargs),
                rx.el.div(
                    rx.el.h1("Redirecting..."),
                    class_name="flex items-center justify-center h-screen",
                ),
            ),
            on_mount=AuthState.check_auth,
        )

    return page_with_auth_check