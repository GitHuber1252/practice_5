class Autoshop:
    """Класс, представляющий магазин автомобилей."""
    
    def __init__(self,  costs, years_of_releases, car_name, car_model, amount_of_km):
        """
        
        
        :param costs: Стоимость (массив)
        
        :param years_of_releaes: Отчество (массив)
        :param car_name: Наименование автомобиля (строка)
        :param car_model: Модель авто (строка)
        :param amount_of_km: Пробег (массив)
        """
        self.costs = costs
        self.amount_of_km= amount_of_km
        self.car_name = car_name
        self.car_model = car_model
        self.year_of_releases = years_of_releases
    
   
    

if __name__ == "__main__":
    
    costs = [1200000, 2000000]
    years_of_releases = [2022, 2023, 2024, 2025, 2026]

    car_name="Lada",
    car_model="Vesta",
    amount_of_km = [100, 1000, 200000]
    
print(Autoshop)