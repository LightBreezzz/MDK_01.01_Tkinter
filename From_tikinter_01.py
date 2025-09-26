import tkinter as tk

# Словарь: код цвета -> название цвета
colors = {
    "#ff0000": "красный",
    "#ff7d00": "оранжевый",
    "#ffff00": "желтый",
    "#00ff00": "зеленый",
    "#007dff": "голубой",
    "#0000ff": "синий",
    "#7d00ff": "фиолетовый"
}

def on_button_click(color_code):
    # Вставить код цвета в поле ввода
    entry_field.delete(0, tk.END)  # Очистить поле (для Entry — 0, а не 1.0)
    entry_field.insert(0, color_code)
    # Вывести название цвета в метку
    label.config(text=colors[color_code])

# Создание главного окна
root = tk.Tk()
root.title("Цвета радуги")

# Однострочное поле ввода с выравниванием по центру
entry_field = tk.Entry(root, width=15, font=("Arial", 12), justify=tk.CENTER)
entry_field.pack(pady=10)

# Метка для названия цвета
label = tk.Label(root, text="Выберите цвет", font=("Arial", 14))
label.pack(pady=5)

# Создание кнопок
for color_code in colors:
    btn = tk.Button(
        root,
        bg=color_code,
        width=20,
        height=2,
        command=lambda c=color_code: on_button_click(c)
    )
    btn.pack(pady=2)

# Запуск основного цикла
root.mainloop()