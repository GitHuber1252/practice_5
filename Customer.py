import random

class Customer:
    """Класс, представляющий покупателя автомобиля."""
    
    def __init__(self, first_name, last_name, patronymic, money_balance, car_name, car_model, year, mileage, car_price):
        """
        Инициализация объекта покупателя.
        
        :param first_name: Имя (строка)
        :param last_name: Фамилия (строка)
        :param patronymic: Отчество (строка)
        :param money_balance: Состояние денежного счета (число)
        :param car_name: Наименование автомобиля (строка)
        :param car_model: Модель авто (строка)
        :param year: Год выпуска (целое число)
        """
        self.first_name = first_name
        self.last_name = last_name
        self.patronymic = patronymic
        self.money_balance = money_balance
        self.bonus_points = random.randint(0, 100000)
        self.car_name = car_name
        self.car_model = car_model
        self.year = year
        self.mileage = mileage
        self.car_price = car_price
    
    def __str__(self):
        """Строковое представление объекта покупателя."""
        return (f"Покупатель: {self.last_name} {self.first_name} {self.patronymic}\n"
                f"Денежный счет: {self.money_balance} руб.\n"
                f"Бонусные баллы: {self.bonus_points}\n"
                f"Автомобиль: {self.car_name} {self.car_model}, {self.year} г.в.")

    def count_amount_of_money(self):
        """Возращает общую сумму на балансе пользователя"""
        
        return self.bonus_points + self.money_balance
    
    


if __name__ == "__main__":
    
    first_name="John",
    last_name="Doe",
    patronymic="Michael",
    money_balance=50000.50,
    car_name="Toyota",
    car_model="Camry",
    year=2020
    
print(Customer)