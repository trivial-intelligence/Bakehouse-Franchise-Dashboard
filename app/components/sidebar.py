import reflex as rx


def sidebar_link(text: str, href: str) -> rx.Component:
    return rx.el.a(
        rx.el.p(
            text,
            class_name=rx.cond(
                rx.State.router.page.path == href,
                "bg-gray-100 text-gray-900",
                "text-gray-600 hover:bg-gray-50",
            ),
        ),
        href=href,
        class_name="block w-full px-4 py-2 rounded-md text-sm font-medium",
    )


def sidebar() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("pie-chart", class_name="h-8 w-8 text-teal-600"),
            rx.el.h2(
                "Bakehouse",
                class_name="text-xl font-bold text-gray-800 ml-2 font-['Montserrat']",
            ),
            class_name="flex items-center p-4 border-b border-gray-200",
        ),
        rx.el.nav(
            sidebar_link("Dashboard", "/"),
            sidebar_link("Transactions", "/transactions"),
            sidebar_link("Franchises", "/franchises"),
            class_name="p-4 space-y-2",
        ),
        class_name="h-screen w-64 bg-white border-r border-gray-200 fixed top-0 left-0",
    )