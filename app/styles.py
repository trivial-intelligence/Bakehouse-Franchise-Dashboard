import reflex as rx

TOOLTIP_PROPS = {
    "content_style": {
        "background": "white",
        "borderColor": "#E8E8E8",
        "borderRadius": "0.5rem",
        "boxShadow": "0 2px 4px rgba(0,0,0,0.1)",
        "fontFamily": "Montserrat",
        "fontSize": "12px",
        "padding": "0.5rem 0.75rem",
    },
    "item_style": {},
    "label_style": {"color": "#333"},
    "separator": ": ",
}


def get_recharts_tooltip_style(chart_type: str) -> str:
    base_classes = "[&_.recharts-tooltip-cursor]:stroke-gray-300 [&_.recharts-tooltip-cursor]:stroke-1 [&_.recharts-text]:!fill-gray-700 "
    pie_classes = "[&_.recharts-tooltip-item-list]:flex [&_.recharts-tooltip-item-list]:flex-col [&_.recharts-tooltip-item-list]:gap-1"
    if chart_type == "pie":
        return base_classes + pie_classes
    return (
        base_classes
        + "[&_.recharts-tooltip-item]:pb-1 [&_.recharts-tooltip-item-list]:!space-y-1"
    )