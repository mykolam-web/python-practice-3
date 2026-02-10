# Конвертер температури

print("=" * 35)
print("КОНВЕРТЕР ТЕМПЕРАТУРИ")
print("=" * 35)

celsius = 25  # Температура в градусах Цельсія

# Конвертація з Цельсія у Фаренгейти
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C = {fahrenheit}°F")

# Зворотна конвертація з Фаренгейтів у Цельсії
converted_celsius = (fahrenheit - 32) * 5 / 9
print(f"{fahrenheit}°F = {converted_celsius}°C")

print("=" * 35)
