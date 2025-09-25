import reflex as rx
from app.states.state import State
from app.styles import TOOLTIP_PROPS, get_recharts_tooltip_style


def top_franchises_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="total_revenue",
            name="Revenue",
            fill="#0d9488",
            radius=[4, 4, 0, 0],
        ),
        rx.recharts.x_axis(data_key="name", stroke="#9ca3af", font_size=12),
        rx.recharts.y_axis(stroke="#9ca3af", font_size=12),
        data=State.top_franchises,
        height=250,
        class_name=get_recharts_tooltip_style("bar"),
    )


def top_products_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="total_quantity_sold",
            name="Quantity Sold",
            fill="#f59e0b",
            radius=[4, 4, 0, 0],
        ),
        rx.recharts.x_axis(
            data_key="product", stroke="#9ca3af", font_size=12, interval=0
        ),
        rx.recharts.y_axis(stroke="#9ca3af", font_size=12),
        data=State.top_products,
        height=250,
        layout="vertical",
        margin={"left": 100, "right": 20},
        class_name=get_recharts_tooltip_style("bar"),
    )


def revenue_pie_chart() -> rx.Component:
    return rx.recharts.pie_chart(
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.pie(
            rx.foreach(
                State.pie_chart_data, lambda item: rx.recharts.cell(fill=item["fill"])
            ),
            data=State.pie_chart_data,
            data_key="revenue",
            name_key="name",
            cx="50%",
            cy="50%",
            outer_radius="80%",
            inner_radius="60%",
            padding_angle=5,
            stroke="none",
            label_line=False,
        ),
        height=300,
        class_name=get_recharts_tooltip_style("pie"),
    )