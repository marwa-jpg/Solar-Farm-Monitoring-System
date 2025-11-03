import reflex as rx


def metric_card(title: str, value: str, icon: str, trend: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(title, class_name="text-sm font-medium text-gray-500"),
            rx.icon(tag=icon, class_name="h-5 w-5 text-gray-400"),
            class_name="flex items-center justify-between",
        ),
        rx.el.div(
            rx.el.p(
                value, class_name="text-3xl font-bold text-gray-800 font-['Raleway']"
            ),
            rx.el.p(trend, class_name="text-xs text-gray-500"),
            class_name="mt-2",
        ),
        class_name="rounded-xl border bg-white p-6 shadow-sm hover:shadow-md transition-shadow",
    )