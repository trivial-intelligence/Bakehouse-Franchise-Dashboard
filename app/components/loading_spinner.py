import reflex as rx


def loading_spinner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-teal-500"
        ),
        class_name="fixed inset-0 bg-white bg-opacity-75 flex items-center justify-center z-50",
    )