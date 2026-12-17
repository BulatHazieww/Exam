import json
try:
    # ЧТЕНИЕ ВХОДНОГО ФАЙЛА
    with open(
        "V_10_data.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    # СОЗДАЕМ РОДИТЕЛЬСКИЙ КЛАСС
    class BaseOrder:
        def __init__(self, order_id, customer_name,order_date, status):
            self.__order_id = order_id
            self.customer_name = customer_name
            self.order_date = order_date
            self.status = status

        def __str__(self): # прописываем метод __str__
            return (
                f"Order ID: {self.__order_id}, "
                f"Customer: {self.customer_name}, "
                f"Status: {self.status}")

        def get_order_id(self):
            return self.__order_id


    # СОЗДАЕМ ДОЧЕРНИЙ КЛАСС(НАСЛЕДОВАНИЕ)
    class Order(BaseOrder):
        def __init__(self, order_id, customer_name, order_date,status, shipping_method, city, items):
            super().__init__(order_id, customer_name, order_date, status)
            self.shipping_method = shipping_method
            self.city = city
            self.items = items

        def __eq__(self, other):# прописываем метод __eq__
            if not isinstance(other, Order):
                return False
            return self.get_order_id() == other.get_order_id()


    # СОЗДАНИЕ ОБЪЕКТОВ КЛАССА Order
    orders = []
    for item in data:
        order = Order(
            item["order_id"],
            item["customer_name"],
            item["order_date"],
            item["status"],
            item["shipping_method"],
            item["city"],
            item["items"])
        orders.append(order)



    # ПОДСЧЕТ ЗАКАЗОВ ПО СТАТУСАМ
    def count_by_status(orders):
        statuses = {
            "Pending": 0,
            "Shipped": 0,
            "Delivered": 0,
            "Canceled": 0,
            "Refunded": 0
        }
        for order in orders:
            if order.status in statuses:
                statuses[order.status] += 1
        return statuses



    # РАСЧЕТ ВЫРУЧКИ ПО ГОРОДАМ
    def revenue_by_city(orders):
        cities = {}
        for order in orders:
            if order.status == "Delivered":
                total = 0
                for item in order.items:
                    total += item["quantity"] * item["unit_price"]
                if order.city not in cities:
                    cities[order.city] = 0
                cities[order.city] += total
        return {
            city: round(total, 2)
            for city, total in cities.items()
        }



    # ПОИСК САМОГО ПОПУЛЯРНОГО ТОВАРА
    def find_popular_product(orders):
        products = {}
        for order in orders:
            if order.status == "Delivered":
                for item in order.items:
                    name = item["product"]
                    if name not in products:
                        products[name] = {
                            "category": item["category"],
                            "quantity": 0}
                    products[name]["quantity"] += item["quantity"]
        if not products:
            return None
        popular = max(products,key=lambda name: products[name]["quantity"])
        return {
            "product": popular,
            "category": products[popular]["category"],
            "quantity": products[popular]["quantity"]}



    # ТОП-3 КЛИЕНТА ПО СУММЕ РАСХОДОВ
    def find_top_customers(orders):
        customers = {}
        for order in orders:
            if order.status == "Delivered":
                total = 0
                for item in order.items:
                    total += item["quantity"] * item["unit_price"]
                name = order.customer_name
                if name not in customers:
                    customers[name] = {
                        "city": order.city,
                        "total_spent": 0}
                customers[name]["total_spent"] += total
        top_customers = sorted(customers.items(),key=lambda item: item[1]["total_spent"],reverse=True)
        results = []
        for name, info in top_customers[:3]:
            results.append({
                "customer_name": name,
                "city": info["city"],
                "total_spent": round(info["total_spent"], 2)})
        return results




    # ВЫПОЛНЯЕМ РАСЧЕТЫ
    status_counts = count_by_status(orders)
    city_revenue = revenue_by_city(orders)
    popular_product = find_popular_product(orders)
    top_customers = find_top_customers(orders)



    # СОБИРАЕМ РЕЗУЛЬТАТЫ
    results = {"Количество заказов по каждому статусу": status_counts,
            "Выручка по городам": city_revenue,
            "Самый популярный продукт": popular_product,
            "Топ-3 покупателя": top_customers}
    # ЗАПИСЫВАЕМ РЕЗУЛЬТАТЫ
    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(results,file,ensure_ascii=False,indent=4)
    print("Результаты сохранены в result.json!")



except FileNotFoundError:
    print("Ошибка: файл не найден!")

except json.JSONDecodeError:
    print("Ошибка: некорректный JSON!")

except KeyError as error:
    print("Отсутствует ключ:", error)

except (TypeError, ValueError) as error:
    print("Ошибка в данных:", error)