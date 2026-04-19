from Autoshop import Autoshop
from Customer import Customer
from Order import Order

def create_sample_shops():
    shops = []
    shops.append(Autoshop(
        shop_name="АвтоМир",
        car_names_data=[["Lada", "Toyota", "Kia"], ["Vesta", "Camry", "Rio"]],
        costs=[1_200_000, 2_500_000, 1_100_000],
        years=[2022, 2023, 2021],
        mileages=[100, 15_000, 50_000]
    ))
    shops.append(Autoshop(
        shop_name="АвтоСити",
        car_names_data=[["Lada", "Hyundai", "Renault"], ["Vesta", "Solaris", "Logan"]],
        costs=[1_150_000, 1_400_000, 900_000],
        years=[2023, 2022, 2020],
        mileages=[500, 10_000, 70_000]
    ))
    shops.append(Autoshop(
        shop_name="АвтоПремиум",
        car_names_data=[["BMW", "Audi", "Mercedes"], ["X5", "A6", "E200"]],
        costs=[4_500_000, 3_800_000, 5_200_000],
        years=[2023, 2022, 2024],
        mileages=[5_000, 20_000, 1_000]
    ))
    shops.append(Autoshop(
        shop_name="Гараж",
        car_names_data=[["Ford", "Volkswagen"], ["Focus", "Polo"]],
        costs=[850_000, 950_000],
        years=[2019, 2021],
        mileages=[80_000, 60_000]
    ))
    shops.append(Autoshop(
        shop_name="АвтоЛидер",
        car_names_data=[["Toyota", "Lada"], ["Camry", "Vesta"]],
        costs=[2_300_000, 1_180_000],
        years=[2023, 2022],
        mileages=[12_000, 300]
    ))
    return shops

def input_customer():
    print("\n--- Ввод данных покупателя ---")
    first_name = input("Введите Фамилию: ")
    last_name = input("Введите Имя: ")
    patronymic = input("Введите Отчество: ")
    money_balance = int(input("Введите количество средств: "))
    brand = input("Желаемая марка автомобиля: ")
    model = input("Желаемая модель автомобиля: ")
    year = int(input("Минимальный год выпуска: "))
    mileage = int(input("Максимальный пробег (км): "))
    cost = int(input("Максимальная цена (руб): "))
    return Customer(first_name, last_name, patronymic, money_balance , brand, model, year, mileage, cost)

def main():
    shops = create_sample_shops()
    print("Создано 5 магазинов:")
    for shop in shops:
        print(f"  {shop}")

    customer = input_customer()
    for i in shops:
        order_in_chosen_autoshop = Order.check_availability(customer, i)

    if order_in_chosen_autoshop:
        print("\n--- Заказ успешно оформлен ---")
        print(f"Покупатель: {customer.first_name +" "+ customer.last_name +" "+ customer.patronymic}")
        print(f"Магазин: {order_in_chosen_autoshop.shop_name}")
        print(f"Автомобиль: {customer.car_name}")
        print(f"Стоимость: {customer.car_price} руб.")
        print("\nОбновлённый список магазинов (после удаления купленного авто):")
        for shop in shops:
            print(f"  {shop}")
    else:
        print("\n--- Заказ не может быть оформлен ---")
        print("Подходящего автомобиля не найдено ни в одном магазине.")

if __name__ == "__main__":
    main()