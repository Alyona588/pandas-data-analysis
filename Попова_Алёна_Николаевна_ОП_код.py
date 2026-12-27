import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Установка базового состояния генератора для воспроизводимости результатов
np.random.seed(42)

# Генерируем массив из 1000 случайных целых чисел в диапазоне [-10000, 10000]
random_data = np.random.randint(low=-10000, high=10001, size=1000)

# Формируем структуру данных Series и задаем имя колонки
data_series = pd.Series(random_data, name="generated_numbers")

# Вывод первых 5 элементов для проверки корректности
print("Первые 5 элементов:")
print(data_series.head())
print("-" * 30)

# Сохранение данных в текстовый формат CSV
data_series.to_csv("dataset.csv", index=True, encoding="utf-8")

# Загружаем сохраненный ранее файл с данными 
data_series = pd.read_csv("dataset.csv", index_col=0)["generated_numbers"]

# Находим пропуски и дубликаты в данных
missing_values = data_series.isna().sum()
duplicate_values = data_series.duplicated().sum()

print(f"Пустых ячеек найдено: {missing_values}")
print(f"Повторяющихся чисел найдено: {duplicate_values}")
print("-" * 30)

# 3. Удаляем цифровой мусор
cleaned_series = data_series.dropna()              # Удаляет пустые строки
cleaned_series = cleaned_series.drop_duplicates()  # Удаляет повторы чисел

print(f"Размер данных после очистки: {len(cleaned_series)}")

# ==========================================

# Программная реализация аналитических задач раздела
min_val = data_series.min()          # Минимальное значение
max_val = data_series.max()          # Максимальное значение
total_sum = data_series.sum()        # Сумма всех элементов
std_dev = data_series.std()          # Среднеквадратическое отклонение

# Подсчет количества повторяющихся значений (дубликатов)
duplicated_count = data_series.duplicated().sum()

# Вывод структуры сводного анализа данных
print(f"Минимум: {min_val} | Максимум: {max_val}")
print(f"Сумма: {total_sum} | СКО: {std_dev}")
print(f"Количество повторов (дубликатов): {duplicated_count}")

# ==========================================

# ПОСТРОЕНИЕ ЛИНЕЙНОГО ГРАФИКА

plt.figure(figsize=(10, 5))  # Задаем размер окна графика
plt.plot(data_series, color='blue', linewidth=1, label='Исходные данные')

# Настройка внешнего вида графика
plt.title('Линейный график исходных данных Series')
plt.xlabel('Индекс элемента (от 0 до 999)')
plt.ylabel('Значение числа')
plt.grid(True)  # Включаем сетку
plt.legend()    # Отображаем легенду
plt.show()      # Показывает первый график

# ==========================================

# ОКРУГЛЕНИЕ И СТРОИТЕЛЬСТВО ГИСТОГРАММЫ

# Округляем значения до сотен по математическому правилу (-2 знака после запятой)
# Метод round() в pandas округляет к ближайшему четному числу, 
# что является стандартным точным математическим правилом.
rounded_data = data_series.round(-2)

plt.figure(figsize=(10, 5))
# Построение прямоугольной гистограммы
# bins=30 задает количество прямоугольников (столбцов)
plt.hist(rounded_data, bins=30, color='pink', edgecolor='black', alpha=0.7)

# Настройка внешнего вида гистограммы
plt.title('Гистограмма данных')
plt.xlabel('Диапазоны значений')
plt.ylabel('Частота (сколько раз число встретилось)')
plt.grid(True)
plt.show()  # Показывает второй график

# ==========================================
# ЗАДАНИЕ: СФОРМИРОВАТЬ DATAFRAME И ДОБАВИТЬ СТОЛБЦЫ

# Создаем пустой DataFrame и добавляем туда наш исходный Series
df = pd.DataFrame(data_series)

# Чтобы сортировка внутри новых столбцов работала независимо 
# и строки не перемешивали исходный порядок, мы сортируем значения 
# и сбрасываем индексы с помощью .reset_index(drop=True)

# 1. Добавляем столбец с сортировкой по возрастанию
df["Сортировка_по_возрастанию"] = data_series.sort_values(ascending=True).reset_index(drop=True)

# 2. Добавляем столбец с сортировкой по убыванию
df["Сортировка_по_убыванию"] = data_series.sort_values(ascending=False).reset_index(drop=True)

# ПРОВЕРКА РЕЗУЛЬТАТА (Вывод первых 10 строк таблицы)
print("Итоговая таблица DataFrame (первые 10 строк):")
print(df.head(10))

# ==========================================
# ЗАДАНИЕ: ПОСТРОЕНИЕ ДВУХ ГРАФИКОВ НА ОДНОМ ХОЛСТЕ

plt.figure(figsize=(10, 6))  # Задаем размер окна графика

# Строим первую линию — сортировка по возрастанию (синий цвет)
plt.plot(df["Сортировка_по_возрастанию"], color='green', linewidth=2, label='По возрастанию')

# Строим вторую линию — сортировка по убыванию (красный цвет)
plt.plot(df["Сортировка_по_убыванию"], color='red', linewidth=2, label='По убыванию')

# Настройка внешнего вида совмещенного графика
plt.title('Совмещенный линейный график отсортированных значений')
plt.xlabel('Индекс элемента (от 0 до 999)')
plt.ylabel('Значение числа')

plt.grid(True)  # Включаем сетку для удобства чтения значений
plt.legend()    # Отображаем окно с пояснением цветов линий

# Показываем готовый график на экране
plt.show()
 

            