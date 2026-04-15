class Autoshop:
    """Класс, представляющий магазин автомобилей."""
    
    def __init__(self,  costs, years_of_releases, car_name, car_model, amount_of_km):
        """
        
        
        :param costs: Стоимость (массив)
        
        :param years_of_releaes: Отчество (массив)
        :param car_name: Наименование автомобиля (строка)
        :param car_model: Модель авто (строка)
        :param year: Года выпуска (массив)
        """
        self.costs = costs
        self.amount_of_km= amount_of_km
        self.car_name = car_name
        self.car_model = car_model
        self.year_of_releases = years_of_releases
    
   
    
    

# Пример использования
if __name__ == "__main__":
    
    first_name="",
    last_name="Doe",
    patronymic="Michael",
    money_balance=50000.50,
    car_name="Lada",
    car_model="Vesta",
    year=2020
    
print(Autoshop)