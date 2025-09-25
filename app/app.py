import reflex as rx
from app.states.state import State
from app.components.sidebar import sidebar
from app.components.loading_spinner import loading_spinner
from app.components.dashboard_page import dashboard_page
from app.components.transactions_page import transactions_page
from app.components.franchises_page import franchises_page


def base_layout(child: rx.Component) -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(child, class_name="ml-64"),
        rx.cond(State.is_loading, loading_spinner()),
        class_name="font-['Montserrat'] bg-gray-50 min-h-screen",
    )


def index() -> rx.Component:
    return base_layout(dashboard_page())


def transactions() -> rx.Component:
    return base_layout(transactions_page())


def franchises() -> rx.Component:
    return base_layout(franchises_page())


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, on_load=State.load_data)
app.add_page(transactions, route="/transactions", on_load=State.load_data)
app.add_page(franchises, route="/franchises", on_load=State.load_data)