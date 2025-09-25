import reflex as rx
from app.states.state import State, Franchise
from app.components.charts import revenue_pie_chart


def fr_sort_icon(column: str) -> rx.Component:
    return rx.el.span(
        rx.cond(
            (State.franchises_sort_by == column) & State.franchises_sort_asc,
            rx.icon("arrow-up", size=14),
            rx.cond(
                (State.franchises_sort_by == column) & ~State.franchises_sort_asc,
                rx.icon("arrow-down", size=14),
                rx.icon("unfold-vertical", size=14, class_name="text-gray-400"),
            ),
        ),
        class_name="ml-2",
    )


def fr_th_sortable(text: str, column: str) -> rx.Component:
    return rx.el.th(
        rx.el.button(
            text,
            fr_sort_icon(column),
            on_click=lambda: State.sort_franchises(column),
            class_name="flex items-center",
        ),
        class_name="p-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer",
    )


def franchise_row(franchise: Franchise) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.input(
                type="checkbox",
                on_change=lambda: State.toggle_franchise_selection(
                    franchise["franchiseID"]
                ),
                checked=State.selected_franchises.contains(franchise["franchiseID"]),
                class_name="h-4 w-4 rounded border-gray-300 text-teal-600 focus:ring-teal-500",
            ),
            class_name="p-3",
        ),
        rx.el.td(franchise["name"], class_name="p-3 text-sm font-medium text-gray-800"),
        rx.el.td(franchise["city"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(franchise["country"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(franchise["size"], class_name="p-3 text-sm text-gray-700"),
        rx.el.td(
            f"${franchise['revenue']:,.2f}",
            class_name="p-3 text-sm font-semibold text-teal-700",
        ),
        class_name="border-b border-gray-200 hover:bg-gray-50",
    )


def franchises_page() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Franchises",
            class_name="text-3xl font-bold text-gray-800 mb-6 font-['Montserrat']",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "All Franchises",
                    class_name="text-lg font-semibold text-gray-700 mb-4",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Select",
                                    class_name="p-3 text-left text-xs font-medium text-gray-500 uppercase",
                                ),
                                fr_th_sortable("Name", "tag"),
                                fr_th_sortable("City", "church"),
                                fr_th_sortable("Country", "currency"),
                                fr_th_sortable("Size", "scale"),
                                fr_th_sortable("Revenue", "receipt"),
                                class_name="bg-gray-50",
                            )
                        ),
                        rx.el.tbody(rx.foreach(State.sorted_franchises, franchise_row)),
                        class_name="w-full",
                    ),
                    class_name="bg-white rounded-lg border border-gray-200 shadow-sm overflow-x-auto",
                ),
                class_name="lg:col-span-2",
            ),
            rx.el.div(
                rx.el.h2(
                    "Relative Revenue",
                    class_name="text-lg font-semibold text-gray-700 mb-4",
                ),
                rx.el.div(
                    rx.cond(
                        State.pie_chart_data.length() > 0,
                        revenue_pie_chart(),
                        rx.el.div(
                            rx.icon("pie-chart", class_name="h-12 w-12 text-gray-300"),
                            rx.el.p(
                                "Select franchises to compare revenue",
                                class_name="text-sm text-gray-500 mt-2",
                            ),
                            class_name="flex flex-col items-center justify-center h-full text-center",
                        ),
                    ),
                    class_name="bg-white p-6 rounded-lg border border-gray-200 shadow-sm h-[350px] flex items-center justify-center",
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6",
        ),
        class_name="p-6 sm:p-8",
    )