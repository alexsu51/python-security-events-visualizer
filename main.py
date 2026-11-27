import pandas as pd
import matplotlib.pyplot as plt

# Загружаем данные из JSON-файла в датафрейм.
df = pd.read_json("events.json")

# Разворачиваем словари из столбца events в отдельные столбцы:
# timestamp — время события, signature — тип события.
df = pd.json_normalize(df["events"])

# Подсчитываем количество событий каждого типа.
signature_counts = df["signature"].value_counts()

# Создаём область для графика размером 14 × 7 дюймов.
fig, ax = plt.subplots(figsize=(14, 7))

# Строим горизонтальную столбчатую диаграмму.
# Сортировка размещает наиболее частые события вверху.
signature_counts.sort_values().plot.barh(ax=ax)

# Показываем количество событий рядом с каждым столбцом.
for container in ax.containers:
    ax.bar_label(container, padding=3)

# Добавляем заголовок и подписи осей.
ax.set_title("Распределение событий информационной безопасности")
ax.set_xlabel("Количество событий")
ax.set_ylabel("Тип события (signature)")

# Подгоняем отступы, чтобы подписи помещались на изображении.
fig.tight_layout()

# Сохраняем график в текущую папку запуска для добавления в Git.
fig.savefig("events_distribution.png", dpi=150, bbox_inches="tight")

# Отображаем график в отдельном окне.
plt.show()
