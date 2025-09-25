import reflex as rx
from typing import TypedDict, Any
from app.databricks_utils import async_query_df


class Franchise(TypedDict):
    franchiseID: int
    name: str
    city: str
    district: str
    zipcode: str
    country: str
    size: str
    revenue: float
    fill: str


class Transaction(TypedDict):
    transactionID: int
    customer_name: str
    franchise_name: str
    dateTime: str
    product: str
    quantity: int
    totalPrice: int


class Customer(TypedDict):
    name: str
    transaction_count: int


class Product(TypedDict):
    product: str
    total_quantity_sold: int


class TopFranchise(TypedDict):
    name: str
    total_revenue: float


class State(rx.State):
    top_franchises: list[TopFranchise] = []
    active_customers: list[Customer] = []
    top_products: list[Product] = []
    all_transactions: list[Transaction] = []
    all_franchises: list[Franchise] = []
    transactions_sort_by: str = "dateTime"
    transactions_sort_asc: bool = False
    franchises_sort_by: str = "revenue"
    franchises_sort_asc: bool = False
    customer_filter: str = ""
    franchise_filter: str = ""
    selected_franchises: set[int] = set()
    is_loading: bool = True

    @rx.event(background=True)
    async def load_data(self):
        async with self:
            self.is_loading = True
        franchises_df = await async_query_df("""
            SELECT f.name, SUM(t.totalPrice) as total_revenue
            FROM sales_transactions t
            JOIN sales_franchises f ON t.franchiseID = f.franchiseID
            GROUP BY f.name
            ORDER BY total_revenue DESC
            LIMIT 5
            """)
        customers_df = await async_query_df("""
            SELECT c.first_name || ' ' || c.last_name as name, COUNT(t.transactionID) as transaction_count
            FROM sales_transactions t
            JOIN sales_customers c ON t.customerID = c.customerID
            GROUP BY name
            ORDER BY transaction_count DESC
            LIMIT 5
            """)
        products_df = await async_query_df("""
            SELECT product, SUM(quantity) as total_quantity_sold
            FROM sales_transactions
            GROUP BY product
            ORDER BY total_quantity_sold DESC
            LIMIT 5
            """)
        transactions_df = await async_query_df("""
            SELECT t.transactionID, c.first_name || ' ' || c.last_name as customer_name, f.name as franchise_name, t.dateTime, t.product, t.quantity, t.totalPrice
            FROM sales_transactions t
            JOIN sales_customers c ON t.customerID = c.customerID
            JOIN sales_franchises f ON t.franchiseID = f.franchiseID
            LIMIT 1000
            """)
        all_franchises_df = await async_query_df("""
            SELECT f.franchiseID, f.name, f.city, f.district, f.zipcode, f.country, f.size, COALESCE(SUM(t.totalPrice), 0) as revenue
            FROM sales_franchises f
            LEFT JOIN sales_transactions t ON f.franchiseID = t.franchiseID
            GROUP BY f.franchiseID, f.name, f.city, f.district, f.zipcode, f.country, f.size
            """)
        async with self:
            self.top_franchises = franchises_df.to_dict(orient="records")
            self.active_customers = customers_df.to_dict(orient="records")
            self.top_products = products_df.to_dict(orient="records")
            self.all_transactions = transactions_df.to_dict(orient="records")
            colors = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042", "#AF19FF"]
            franchise_data = all_franchises_df.to_dict(orient="records")
            for i, franchise in enumerate(franchise_data):
                franchise["fill"] = colors[i % len(colors)]
            self.all_franchises = franchise_data
            self.is_loading = False

    def toggle_franchise_selection(self, franchise_id: int):
        if franchise_id in self.selected_franchises:
            self.selected_franchises.remove(franchise_id)
        else:
            self.selected_franchises.add(franchise_id)

    @rx.var
    def filtered_transactions(self) -> list[Transaction]:
        data = self.all_transactions
        if self.customer_filter:
            data = [
                t
                for t in data
                if self.customer_filter.lower() in t["customer_name"].lower()
            ]
        if self.franchise_filter:
            data = [
                t
                for t in data
                if self.franchise_filter.lower() in t["franchise_name"].lower()
            ]
        return sorted(
            data,
            key=lambda item: item[self.transactions_sort_by],
            reverse=self.transactions_sort_asc,
        )

    def sort_transactions(self, column: str):
        if self.transactions_sort_by == column:
            self.transactions_sort_asc = not self.transactions_sort_asc
        else:
            self.transactions_sort_by = column
            self.transactions_sort_asc = True

    @rx.var
    def sorted_franchises(self) -> list[Franchise]:
        return sorted(
            self.all_franchises,
            key=lambda item: item[self.franchises_sort_by],
            reverse=self.franchises_sort_asc,
        )

    def sort_franchises(self, column: str):
        if self.franchises_sort_by == column:
            self.franchises_sort_asc = not self.franchises_sort_asc
        else:
            self.franchises_sort_by = column
            self.franchises_sort_asc = True

    @rx.var
    def pie_chart_data(self) -> list[dict]:
        if not self.selected_franchises:
            return []
        selected_data = [
            f
            for f in self.all_franchises
            if f["franchiseID"] in self.selected_franchises
        ]
        return selected_data

    @rx.var
    def total_revenue(self) -> str:
        total = sum((t["totalPrice"] for t in self.all_transactions))
        return f"${total:,.0f}"

    @rx.var
    def total_transactions(self) -> str:
        return f"{len(self.all_transactions):,}"