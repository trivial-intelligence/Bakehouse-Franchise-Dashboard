import reflex as rx
from app.states.state import State, Transaction


def sort_icon(column: str) -> rx.Component:
    return rx.el.span(
        rx.cond(
            (State.transactions_sort_by == column) & State.transactions_sort_asc,
            rx.icon("arrow-up", size=14),
            rx.cond(
                (State.transactions_sort_by == column) & ~State.transactions_sort_asc,
                rx.icon("arrow-down", size=14),
                rx.icon("unfold-vertical", size=14, class_name="text-gray-400"),
            ),
        ),
        class_name="ml-2",
    )


def th_sortable(text: str, column: str) -> rx.Component:
    return rx.el.th(
        rx.el.button(
            text,
            sort_icon(column),
            on_click=lambda: State.sort_transactions(column),
            class_name="flex items-center",
        ),
        class_name="p-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer",
    )


def transaction_row(transaction: Transaction) -> rx.Component:
    return rx.el.tr(
        rx.el.td(transaction["transactionID"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(
            transaction["customer_name"],
            class_name="p-3 text-sm font-medium text-gray-800",
        ),
        rx.el.td(transaction["franchise_name"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(
            transaction["dateTime"].to_string().split("T")[0],
            class_name="p-3 text-sm text-gray-700",
        ),
        rx.el.td(transaction["product"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(transaction["quantity"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(
            f"${transaction['totalPrice']}",
            class_name="p-3 text-sm font-semibold text-teal-700",
        ),
        class_name="border-b border-gray-200 hover:bg-gray-50",
    )


def transactions_page() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Transactions",
            class_name="text-3xl font-bold text-gray-800 mb-6 font-['Montserrat']",
        ),
        rx.el.div(
            rx.el.input(
                placeholder="Filter by customer...",
                on_change=State.set_customer_filter,
                class_name="w-full md:w-1/3 p-2 border border-gray-300 rounded-md text-sm focus:ring-teal-500 focus:border-teal-500",
            ),
            rx.el.input(
                placeholder="Filter by franchise...",
                on_change=State.set_franchise_filter,
                class_name="w-full md:w-1/3 p-2 border border-gray-300 rounded-md text-sm focus:ring-teal-500 focus:border-teal-500",
            ),
            class_name="flex flex-col md:flex-row gap-4 mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        th_sortable("ID", "ticket_minus"),
                        th_sortable("Customer", "receipt_text"),
                        th_sortable("Franchise", "chevron_first"),
                        th_sortable("Date", "file_clock"),
                        th_sortable("Product", "target"),
                        th_sortable("Quantity", "volume"),
                        th_sortable("Total Price", "ticket_percent"),
                        class_name="bg-gray-50",
                    )
                ),
                rx.el.tbody(rx.foreach(State.filtered_transactions, transaction_row)),
                class_name="w-full",
            ),
            class_name="bg-white rounded-lg border border-gray-200 shadow-sm overflow-x-auto",
        ),
        class_name="p-6 sm:p-8",
    )