# (advanced)

# Обчислення коренів
square_root = 144 ** 0.5  # Квадратний корінь з 144
cube_root = 27 ** (1/3)   # Кубічний корінь з 27

print("Квадратний корінь з 144:", square_root)
print("Кубічний корінь з 27:", cube_root)

print("=" * 30)

# Геометрія (діагональ прямокутника)
width = 12   # Ширина
height = 5   # Висота

diagonal = (width**2 + height**2) ** 0.5  # Теорема Піфагора
print("Діагональ прямокутника:", diagonal)

print("=" * 30)

# Калькулятор знижок
price1 = 120
price2 = 80
price3 = 100

discount = 0.25  # Знижка 25%

total_price = price1 + price2 + price3  # Загальна сума
saved_money = total_price * discount    # Сума економії
final_price = total_price - saved_money # Ціна зі знижкою

print("Загальна сума:", total_price)
print("Економія:", saved_money)
print("Сума до оплати:", final_price)
