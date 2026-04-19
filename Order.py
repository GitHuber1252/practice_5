

class Order:
    """Класс ЗАКАЗ."""

    def __init__(self, shop_name, customer_name, car_name, car_cost):
        """
        Поля заказа.
        :param shop_name: Название магазина
        :param customer_name: ФИО покупателя
        :param car_name: Наименование автомобиля (например "Lada Vesta")
        :param car_cost: Стоимость автомобиля
        """
        self.shop_name = shop_name
        self.customer_name = customer_name
        self.car_name = car_name
        self.car_cost = car_cost

    @classmethod
    def check_availability(cls, customer, autoshop):
        """
        Проверяет наличие подходящего автомобиля в конкретном магазине.

        :param customer: объект класса Customer
        :param autoshop: объект класса Autoshop
        :return: True, если найден автомобиль, удовлетворяющий всем параметрам покупателя
        """
    
        n = min(len(autoshop.brands), len(autoshop.models), 
                len(autoshop.costs), len(autoshop.years), len(autoshop.mileages))
        
        for i in range(n):
            if (autoshop.brands[i] == customer.car_name and
                autoshop.models[i] == customer.car_model and
                autoshop.years[i] >= customer.year and
                autoshop.mileages[i] <= customer.mileage and
                autoshop.costs[i] <= customer.car_price):
                return autoshop
        return False


