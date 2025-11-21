import tkinter as tk
from tkinter import colorchooser
import random

class ColorPanelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Цветовая панель")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Текущий цвет
        self.current_color = "#FFFFFF"
        
        # Создаем интерфейс
        self.create_widgets()
        
    def create_widgets(self):
        # Верхняя панель с информацией
        info_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        info_frame.pack(fill='x')
        info_frame.pack_propagate(False)
        
        title_label = tk.Label(
            info_frame,
            text="🎨 Цветовая панель",
            font=('Arial', 18, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=15)
        
        # Основная цветовая панель
        self.color_panel = tk.Frame(self.root, bg=self.current_color)
        self.color_panel.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Метка с кодом цвета
        self.color_label = tk.Label(
            self.color_panel,
            text=self.current_color,
            font=('Courier New', 24, 'bold'),
            bg=self.current_color,
            fg=self.get_contrast_color(self.current_color)
        )
        self.color_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Панель кнопок
        buttons_frame = tk.Frame(self.root, bg='#ecf0f1')
        buttons_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        # Предустановленные цвета
        preset_colors = [
            ("Красный", "#e74c3c"),
            ("Синий", "#3498db"),
            ("Зелёный", "#2ecc71"),
            ("Жёлтый", "#f1c40f"),
            ("Фиолетовый", "#9b59b6"),
            ("Оранжевый", "#e67e22"),
            ("Розовый", "#fd79a8"),
            ("Бирюзовый", "#1abc9c")
        ]
        
        # Создаем кнопки предустановленных цветов
        colors_label = tk.Label(
            buttons_frame,
            text="Выберите цвет:",
            font=('Arial', 11, 'bold'),
            bg='#ecf0f1'
        )
        colors_label.pack(pady=(10, 5))
        
        preset_frame = tk.Frame(buttons_frame, bg='#ecf0f1')
        preset_frame.pack(pady=5)
        
        for i, (name, color) in enumerate(preset_colors):
            btn = tk.Button(
                preset_frame,
                text=name,
                bg=color,
                fg='white',
                font=('Arial', 9, 'bold'),
                width=12,
                height=2,
                command=lambda c=color: self.change_color(c),
                relief=tk.RAISED,
                bd=2
            )
            row = i // 4
            col = i % 4
            btn.grid(row=row, column=col, padx=5, pady=5)
        
        # Дополнительные кнопки
        actions_frame = tk.Frame(buttons_frame, bg='#ecf0f1')
        actions_frame.pack(pady=10)
        
        tk.Button(
            actions_frame,
            text="🎲 Случайный цвет",
            command=self.random_color,
            bg='#34495e',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=15,
            pady=8
        ).pack(side='left', padx=5)
        
        tk.Button(
            actions_frame,
            text="🎨 Выбрать цвет...",
            command=self.choose_color,
            bg='#16a085',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=15,
            pady=8
        ).pack(side='left', padx=5)
        
        tk.Button(
            actions_frame,
            text="⚪ Белый",
            command=lambda: self.change_color("#FFFFFF"),
            bg='#bdc3c7',
            fg='#2c3e50',
            font=('Arial', 11, 'bold'),
            padx=15,
            pady=8
        ).pack(side='left', padx=5)
        
        tk.Button(
            actions_frame,
            text="⚫ Чёрный",
            command=lambda: self.change_color("#000000"),
            bg='#2c3e50',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=15,
            pady=8
        ).pack(side='left', padx=5)
    
    def change_color(self, color):
        """Изменить цвет панели"""
        self.current_color = color
        self.color_panel.config(bg=color)
        self.color_label.config(
            text=color.upper(),
            bg=color,
            fg=self.get_contrast_color(color)
        )
    
    def random_color(self):
        """Генерировать случайный цвет"""
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        color = f"#{r:02x}{g:02x}{b:02x}"
        self.change_color(color)
    
    def choose_color(self):
        """Открыть диалог выбора цвета"""
        color = colorchooser.askcolor(
            title="Выберите цвет",
            initialcolor=self.current_color
        )
        if color[1]:  # Если цвет был выбран
            self.change_color(color[1])
    
    def get_contrast_color(self, hex_color):
        """Получить контрастный цвет для текста (чёрный или белый)"""
        # Убираем # и конвертируем в RGB
        hex_color = hex_color.lstrip('#')
        r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
        
        # Вычисляем яркость
        brightness = (r * 299 + g * 587 + b * 114) / 1000
        
        # Если яркость высокая - чёрный текст, иначе - белый
        return '#000000' if brightness > 128 else '#FFFFFF'

if __name__ == "__main__":
    root = tk.Tk()
    app = ColorPanelApp(root)
    root.mainloop()