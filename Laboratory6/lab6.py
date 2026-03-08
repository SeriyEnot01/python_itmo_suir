class sotrudnik:
    """базовый класс - сотрудник"""
    def __init__(self, hours,stavka,k_prem):
        self.hours = hours
        self.stavka = stavka
        self.k_prem = k_prem
    def rasch(self):
        """считает премию сотрудника"""
        zarplata = (self.hours * self.stavka) * self.k_prem
        return round(zarplata,2)
    def baza_markaryna(self):
        """schitaem bazovuy zp"""
        return self.hours*self.stavka
    def __str__(self):
        return (f"Сотрудник: {self.hours}ч, ставка {self.stavka}₽, "
                f"коэф.премии {self.k_prem}")

class star_sotrudnik(sotrudnik):
    """class starshego sotrudnika"""
    def __init__(self, hours,stavka,k_prem,projects_count):
        super().__init__(hours,stavka,k_prem)
        self.projects_count = projects_count
    def sootnos_zkc(self):
        premiya = self.rasch()
        zarplata_baz = self.baza_markaryna()
        zarplata_s_prem = zarplata_baz + premiya
        bonus_za_prj = self.projects_count * 5000
        itog_zp = zarplata_s_prem + bonus_za_prj
        sootnoshenie = itog_zp/self.hours
        return round(sootnoshenie,2)
    def __str__(self):
        return (f"Старший сотрудник: часы{self.hours}, ставка {self.stavka}, "
                f"коэф.премии {self.k_prem}, проекты {self.projects_count}")
class director(sotrudnik):
    """class directora epta"""
    def __init__(self, hours, stavka, k_prem, za_ahuennost):
        super().__init__(hours,stavka,k_prem)
        self.za_ahuennost = za_ahuennost
    def sootnoshenie(self):
        baza = self.baza_markaryna()
        prem = self.rasch()
        itog = baza + prem + self.za_ahuennost
        sootnos = itog / self.hours
        return round(sootnos,2)
    def __str__(self):
        return (f"Директор: часы {self.hours}, ставка {self.stavka},"
                f"коэф.премии {self.k_prem}, награда за ахуительность {self.za_ahuennost}")
# Создаем обычного сотрудника
print("="*50)
sotr = sotrudnik(160, 500, 0.2)  # 160 часов, ставка 500р, премия 20%
print(sotr)
premia = sotr.rasch()
print(f"Размер премии: {premia}₽")
# У обычного сотрудника нет метода 2 (он только в наследниках)
print("-"*30)

# Создаем старшего сотрудника (ведет 3 проекта)
star_sotr = star_sotrudnik(160, 700, 0.25, 3)
print(star_sotr)
premia_star = star_sotr.rasch()
print(f"Размер премии: {premia_star}₽")
sootn_star = star_sotr.sootnos_zkc()
print(f"Соотношение зарплаты к часам: {sootn_star}₽/час")
print("-"*30)

# Создаем директора (с фиксированным окладом 100000)
direktor = director(160, 1500, 0.3, 100000)
print(direktor)
premia_dir = direktor.rasch()
print(f"Размер премии: {premia_dir}₽")
sootn_dir = direktor.sootnoshenie()
print(f"Соотношение зарплаты к часам: {sootn_dir}₽/час")
print("="*50)