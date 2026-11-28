import pandas as pd
from pathlib import Path



# Завдання для всіх варіантів
# 1. Завантажити дані з файлу data/sales_data.csv у DataFrame.
# 2. Вивести перші 5 рядків DataFrame, отримати загальну інформацію про нього та статистичні характеристики числових стовпців.

# Ваш код починається тут

# 1. Завантаження даних
base_dir = Path(__file__).resolve().parent.parent  # папка LAB_11
df = pd.read_csv(base_dir / 'data' / 'sales_data.csv', parse_dates=['date'])

# 2. Первинний аналіз даних
print("Перші 5 рядків:")
print(df.head())
print("\nЗагальна інформація:")
df.info()
print("\nСтатистичні характеристики:")
print(df.describe())


# Подальший код для вашого варіанту

# Приклад виконання завдання (з лекції)
# Розкоментуйте та адаптуйте для свого варіанту


# 3. Вибрати рядки, де день тижня — понеділок
monday_df = df[df['date'].dt.day_of_week == 0]
print("\nРядки з понеділками:")
print(monday_df)

# 4. Сортування даних
sorted_df = df.sort_values(by=['price', 'quantity'], ascending=[True, False])
print("\nВідсортовані дані:")
print(sorted_df)

# 5. Групування та агрегування даних
grouped_df = (
    df.groupby(['store_id', 'product_id'])
      .agg(quantity_sum=('quantity', 'sum'),
           price_mean=('price', 'mean'))
      .reset_index()
)
print("\nЗгруповані дані:")
print(grouped_df)

# 6. Додавання стовпця

df['weekday'] = df['date'].dt.day_name()
print("\nДані з новим стовпцем weekday:")
print(df)

# 7. Видалення стовпців
df = df.drop(columns=['date', 'order_id'])
print("\nДані після видалення стовпців:")
print(df)

# 8. Обробка пропущених значень
df['quantity'] = df['quantity'].fillna(
    df.groupby('store_id')['quantity'].transform('min'))
print("\nДані після заповнення пропущених значень в 'quantity':")
print(df)

# 9. Створення зведеної таблиці
pivot_table = df.pivot_table(values='price', index='store_id',
                             columns='weekday', aggfunc='max')
print("\nЗведена таблиця:")
print(pivot_table)