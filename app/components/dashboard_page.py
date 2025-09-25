import reflex as rx
from app.states.state import State, Customer
from app.components.charts import top_franchises_chart, top_products_chart


def stat_card(title: str, value: rx.Var, icon: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            class_name="p-3 bg-gray-100 rounded-full",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm text-gray-500"),
            rx.el.p(
                value, class_name="text-2xl font-bold text-gray-800 font-['Montserrat']"
            ),
            class_name="ml-4",
        ),
        class_name="flex items-center p-4 bg-white border border-gray-200 rounded-lg shadow-sm",
    )


def customer_row(customer: Customer) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.image(
                src=f"https://api.dicebear.com/9.x/initials/svg?seed={customer['name']}",
                class_name="h-8 w-8 rounded-full",
            ),
            class_name="p-3",
        ),
        rx.el.td(customer["name"], class_name="p-3 text-sm font-medium text-gray-700"),
        rx.el.td(
            customer["transaction_count"],
            class_name="p-3 text-sm text-gray-500 text-right",
        ),
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Bakehouse Performance",
            class_name="text-3xl font-bold text-gray-800 mb-6 font-['Montserrat']",
        ),
        rx.el.div(
            stat_card(
                "Total Revenue", State.total_revenue, "dollar-sign", "text-teal-600"
            ),
            stat_card(
                "Total Transactions",
                State.total_transactions,
                "receipt",
                "text-amber-600",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Top Selling Franchises (Revenue)",
                    class_name="text-lg font-semibold text-gray-700 mb-4",
                ),
                top_franchises_chart(),
                class_name="bg-white p-6 rounded-lg border border-gray-200 shadow-sm",
            ),
            rx.el.div(
                rx.el.h2(
                    "Most Active Customers",
                    class_name="text-lg font-semibold text-gray-700 mb-4",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Avatar",
                                    class_name="p-3 text-left text-xs font-medium text-gray-500 uppercase",
                                ),
                                rx.el.th(
                                    "Name",
                                    class_name="p-3 text-left text-xs font-medium text-gray-500 uppercase",
                                ),
                                rx.el.th(
                                    "Transactions",
                                    class_name="p-3 text-right text-xs font-medium text-gray-500 uppercase",
                                ),
                            )
                        ),
                        rx.el.tbody(rx.foreach(State.active_customers, customer_row)),
                        class_name="w-full",
                    ),
                    class_name="overflow-y-auto h-[250px]",
                ),
                class_name="bg-white p-6 rounded-lg border border-gray-200 shadow-sm",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6",
        ),
        rx.el.div(
            rx.el.h2(
                "Most Purchased Products",
                class_name="text-lg font-semibold text-gray-700 mb-4",
            ),
            top_products_chart(),
            class_name="bg-white p-6 rounded-lg border border-gray-200 shadow-sm",
        ),
        class_name="p-6 sm:p-8",
    )