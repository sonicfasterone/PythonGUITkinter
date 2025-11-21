import tkinter as tk
from tkinter import messagebox
import random

class ClickerGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра Кликер 🖱️")
        self.root.geometry("500x700")
        self.root.resizable(False, False)
        self.root.configure(bg='#1a1a2e')
        
        # Игровые переменные
        self.score = 0
        self.click_power = 1
        self.auto_click_power = 0
        
        # Цены улучшений
        self.upgrade_click_cost = 10
        self.upgrade_auto_cost = 50
        
        # Создаем интерфейс
        self.create_widgets()
        
        # Запускаем автокликер
        self.auto_click()
        
    def create_widgets(self):
        # Заголовок
        header_frame = tk.Frame(self.root, bg='#16213e', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title = tk.Label(
            header_frame,
            text="🖱️ КЛИКЕР ИГРА",
            font=('Arial', 24, 'bold'),
            bg='#16213e',
            fg='#00ff88'
        )
        title.pack(pady=20)
        
        # Панель счёта
        score_frame = tk.Frame(self.root, bg='#1a1a2e')
        score_frame.pack(pady=20)
        
        score_label = tk.Label(
            score_frame,
            text="Очки:",
            font=('Arial', 16, 'bold'),
            bg='#1a1a2e',
            fg='#ffffff'
        )
        score_label.pack()
        
        self.score_display = tk.Label(
            score_frame,
            text="0",
            font=('Arial', 48, 'bold'),
            bg='#1a1a2e',
            fg='#00ff88'
        )
        self.score_display.pack()
        
        # Кнопка клика
        self.click_button = tk.Button(
            self.root,
            text="КЛИКНИ!",
            font=('Arial', 20, 'bold'),
            bg='#e94560',
            fg='white',
            activebackground='#ff6b6b',
            activeforeground='white',
            width=15,
            height=3,
            relief=tk.RAISED,
            bd=5,
            command=self.click
        )
        self.click_button.pack(pady=20)
        
        # Информация о силе клика
        info_frame = tk.Frame(self.root, bg='#1a1a2e')
        info_frame.pack(pady=10)
        
        self.click_info = tk.Label(
            info_frame,
            text=f"💪 Сила клика: {self.click_power}",
            font=('Arial', 12),
            bg='#1a1a2e',
            fg='#ffffff'
        )
        self.click_info.pack()
        
        self.auto_info = tk.Label(
            info_frame,
            text=f"⚡ Авто-клик: {self.auto_click_power}/сек",
            font=('Arial', 12),
            bg='#1a1a2e',
            fg='#ffffff'
        )
        self.auto_info.pack()
        
        # Рамка улучшений
        upgrades_frame = tk.LabelFrame(
            self.root,
            text="🛒 МАГАЗИН УЛУЧШЕНИЙ",
            font=('Arial', 14, 'bold'),
            bg='#16213e',
            fg='#00ff88',
            bd=3,
            relief=tk.GROOVE
        )
        upgrades_frame.pack(pady=20, padx=30, fill='both')
        
        # Улучшение силы клика
        upgrade1_frame = tk.Frame(upgrades_frame, bg='#16213e')
        upgrade1_frame.pack(pady=10, padx=10, fill='x')
        
        tk.Label(
            upgrade1_frame,
            text="🔨 Улучшить клик (+1)",
            font=('Arial', 11, 'bold'),
            bg='#16213e',
            fg='#ffffff'
        ).pack(anchor='w')
        
        self.upgrade_click_label = tk.Label(
            upgrade1_frame,
            text=f"Стоимость: {self.upgrade_click_cost} 💰",
            font=('Arial', 10),
            bg='#16213e',
            fg='#ffd700'
        )
        self.upgrade_click_label.pack(anchor='w')
        
        tk.Button(
            upgrade1_frame,
            text="КУПИТЬ",
            font=('Arial', 10, 'bold'),
            bg='#4CAF50',
            fg='white',
            command=self.upgrade_click,
            width=15
        ).pack(pady=5)
        
        # Улучшение автоклика
        upgrade2_frame = tk.Frame(upgrades_frame, bg='#16213e')
        upgrade2_frame.pack(pady=10, padx=10, fill='x')
        
        tk.Label(
            upgrade2_frame,
            text="⚡ Авто-кликер (+1/сек)",
            font=('Arial', 11, 'bold'),
            bg='#16213e',
            fg='#ffffff'
        ).pack(anchor='w')
        
        self.upgrade_auto_label = tk.Label(
            upgrade2_frame,
            text=f"Стоимость: {self.upgrade_auto_cost} 💰",
            font=('Arial', 10),
            bg='#16213e',
            fg='#ffd700'
        )
        self.upgrade_auto_label.pack(anchor='w')
        
        tk.Button(
            upgrade2_frame,
            text="КУПИТЬ",
            font=('Arial', 10, 'bold'),
            bg='#2196F3',
            fg='white',
            command=self.upgrade_auto,
            width=15
        ).pack(pady=5)
        
        # Кнопка сброса
        tk.Button(
            self.root,
            text="🔄 Начать заново",
            font=('Arial', 10),
            bg='#ff6b6b',
            fg='white',
            command=self.reset_game,
            width=20
        ).pack(pady=10)
    
    def click(self):
        """Обработка клика"""
        self.score += self.click_power
        self.update_display()
        
        # Анимация кнопки
        self.click_button.config(relief=tk.SUNKEN)
        self.root.after(100, lambda: self.click_button.config(relief=tk.RAISED))
        
        # Случайное изменение цвета для эффекта
        colors = ['#e94560', '#ff6b6b', '#ff4757', '#ee5a6f']
        self.click_button.config(bg=random.choice(colors))
    
    def auto_click(self):
        """Автоматические клики"""
        if self.auto_click_power > 0:
            self.score += self.auto_click_power
            self.update_display()
        
        # Повторяем каждую секунду
        self.root.after(1000, self.auto_click)
    
    def upgrade_click(self):
        """Улучшить силу клика"""
        if self.score >= self.upgrade_click_cost:
            self.score -= self.upgrade_click_cost
            self.click_power += 1
            self.upgrade_click_cost = int(self.upgrade_click_cost * 1.5)
            self.update_display()
            messagebox.showinfo("Успех!", f"Сила клика увеличена до {self.click_power}! 💪")
        else:
            messagebox.showwarning("Недостаточно очков", 
                                 f"Нужно {self.upgrade_click_cost} очков!")
    
    def upgrade_auto(self):
        """Улучшить автоклик"""
        if self.score >= self.upgrade_auto_cost:
            self.score -= self.upgrade_auto_cost
            self.auto_click_power += 1
            self.upgrade_auto_cost = int(self.upgrade_auto_cost * 1.8)
            self.update_display()
            messagebox.showinfo("Успех!", f"Авто-клик увеличен до {self.auto_click_power}/сек! ⚡")
        else:
            messagebox.showwarning("Недостаточно очков", 
                                 f"Нужно {self.upgrade_auto_cost} очков!")
    
    def update_display(self):
        """Обновить отображение"""
        self.score_display.config(text=str(self.score))
        self.click_info.config(text=f"💪 Сила клика: {self.click_power}")
        self.auto_info.config(text=f"⚡ Авто-клик: {self.auto_click_power}/сек")
        self.upgrade_click_label.config(text=f"Стоимость: {self.upgrade_click_cost} 💰")
        self.upgrade_auto_label.config(text=f"Стоимость: {self.upgrade_auto_cost} 💰")
    
    def reset_game(self):
        """Сбросить игру"""
        if messagebox.askyesno("Подтверждение", "Начать игру заново?"):
            self.score = 0
            self.click_power = 1
            self.auto_click_power = 0
            self.upgrade_click_cost = 10
            self.upgrade_auto_cost = 50
            self.update_display()
            messagebox.showinfo("Сброс", "Игра начата заново!")

if __name__ == "__main__":
    root = tk.Tk()
    game = ClickerGame(root)
    root.mainloop()