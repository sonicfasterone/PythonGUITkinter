import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        self.root.configure(bg='#2b2b2b')
        
        self.expression = ""
        self.input_text = tk.StringVar()
        
        # Создаем интерфейс
        self.create_widgets()
        
    def create_widgets(self):
        # Поле ввода
        input_frame = tk.Frame(self.root, bg='#2b2b2b', bd=0, highlightthickness=0)
        input_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        input_field = tk.Entry(
            input_frame,
            font=('Arial', 24, 'bold'),
            textvariable=self.input_text,
            bd=0,
            bg='#1e1e1e',
            fg='#ffffff',
            justify='right',
            insertbackground='white'
        )
        input_field.pack(ipady=20, fill='both')
        
        # Фрейм для кнопок
        buttons_frame = tk.Frame(self.root, bg='#2b2b2b')
        buttons_frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))
        
        # Определяем кнопки
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        # Создаем кнопки
        for i, row in enumerate(buttons):
            for j, button in enumerate(row):
                if button == '=':
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=('Arial', 18, 'bold'),
                        bg='#4CAF50',
                        fg='white',
                        bd=0,
                        command=lambda: self.calculate()
                    )
                    btn.grid(row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2)
                elif button in ['C', '⌫']:
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=('Arial', 18, 'bold'),
                        bg='#f44336',
                        fg='white',
                        bd=0,
                        command=lambda b=button: self.clear() if b == 'C' else self.backspace()
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                elif button in ['/', '*', '-', '+', '%']:
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=('Arial', 18, 'bold'),
                        bg='#ff9800',
                        fg='white',
                        bd=0,
                        command=lambda b=button: self.append(b)
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                else:
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=('Arial', 18),
                        bg='#424242',
                        fg='white',
                        bd=0,
                        command=lambda b=button: self.append(b)
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Настройка сетки
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)
    
    def append(self, value):
        self.expression += str(value)
        self.input_text.set(self.expression)
    
    def clear(self):
        self.expression = ""
        self.input_text.set("")
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)
    
    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except:
            self.input_text.set("Ошибка")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()