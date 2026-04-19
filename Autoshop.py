class Autoshop:
    """Класс, представляющий магазин автомобилей."""

    def __init__(self, shop_name, car_names_data, costs, years, mileages):
        """
        Основной конструктор.

        :param shop_name: Название автосалона (строка)
        :param car_names_data: Массив, содержащий два подмассива:
                               - первый подмассив — марки автомобилей,
                               - второй подмассив — модели автомобилей.
                               Например: [["Lada", "Toyota"], ["Vesta", "Camry"]]
        :param costs: Массив стоимостей каждого автомобиля
        :param years: Массив годов выпуска
        :param mileages: Массив пробега
        """
        self.shop_name = shop_name
        self.brands = car_names_data[0]      
        self.models = car_names_data[1]      
        self.costs = costs
        self.years = years
        self.mileages = mileages



    def __str__(self):
        """Представление магазина."""
        header = f"Автосалон «{self.shop_name}»"
        cars = []
        n = min(len(self.brands), len(self.models), len(self.costs), len(self.years), len(self.mileages))
        for i in range(n):
            full_name = f"{self.brands[i]} {self.models[i]}"
            cars.append(
                f"  Авто {i+1} ({full_name}): {self.years[i]} г.в., "
                f"пробег {self.mileages[i]} км, цена {self.costs[i]:,} руб.".replace(',', ' ')
            )
        return header + "\n" + "\n".join(cars)


if __name__ == "__main__":

    car_names = [
        ["Lada", "Toyota", "Kia"],        
        ["Vesta", "Camry", "Rio"]          
    ]

    shop1 = Autoshop(
        shop_name="АвтоМир",
        car_names_data=car_names,
        costs=[1_200_000, 2_500_000, 1_100_000],
        years=[2022, 2023, 2021],
        mileages=[100, 15_000, 50_000]
    )
    print(shop1)
    print("\n" + "-" * 40 + "\n")

