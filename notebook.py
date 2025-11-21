import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from datetime import datetime

class NotebookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Приложение с вкладками")
        self.root.geometry("700x500")
        
        # Создаем Notebook (контейнер для вкладок)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Создаем вкладки
        self.create_home_tab()
        self.create_notes_tab()
        self.create_settings_tab()
        
    def create_home_tab(self):
        """Главная вкладка с приветствием"""
        home_frame = ttk.Frame(self.notebook)
        self.notebook.add(home_frame, text='🏠 Главная')
        
        # Заголовок
        title = tk.Label(
            home_frame,
            text="Добро пожаловать!",
            font=('Arial', 24, 'bold'),
            fg='#2196F3'
        )
        title.pack(pady=30)
        
        # Описание
        desc = tk.Label(
            home_frame,
            text="Это демонстрационное приложение с вкладками\nна основе Tkinter Notebook",
            font=('Arial', 12),
            justify='center'
        )
        desc.pack(pady=10)
        
        # Информация
        info_frame = tk.LabelFrame(home_frame, text="Доступные вкладки", font=('Arial', 10, 'bold'))
        info_frame.pack(pady=20, padx=50, fill='x')
        
        tabs_info = [
            "📱 Главная - текущая страница",
            "📝 Заметки - текстовый редактор с сохранением в .txt",
            "⚙️ Настройки - параметры приложения"
        ]
        
        for info in tabs_info:
            label = tk.Label(info_frame, text=info, font=('Arial', 10), anchor='w')
            label.pack(pady=5, padx=10, anchor='w')
        
        # Дополнительная информация
        info_label = tk.Label(
            home_frame,
            text="💡 Совет: используйте вкладку 'Заметки' для\nсоздания и сохранения текстовых файлов",
            font=('Arial', 10),
            fg='#666666',
            justify='center'
        )
        info_label.pack(pady=20)
    
    def create_notes_tab(self):
        """Вкладка с текстовым редактором"""
        notes_frame = ttk.Frame(self.notebook)
        self.notebook.add(notes_frame, text='📝 Заметки')
        
        # Панель инструментов
        toolbar = tk.Frame(notes_frame, bg='#f0f0f0')
        toolbar.pack(side='top', fill='x')
        
        tk.Button(
            toolbar,
            text="📂 Открыть",
            command=self.open_file,
            bg='#2196F3',
            fg='white',
            font=('Arial', 10),
            padx=10
        ).pack(side='left', padx=5, pady=5)
        
        tk.Button(
            toolbar,
            text="💾 Сохранить",
            command=self.save_file,
            bg='#4CAF50',
            fg='white',
            font=('Arial', 10),
            padx=10
        ).pack(side='left', padx=5, pady=5)
        
        tk.Button(
            toolbar,
            text="📄 Сохранить как...",
            command=self.save_file_as,
            bg='#009688',
            fg='white',
            font=('Arial', 10),
            padx=10
        ).pack(side='left', padx=5, pady=5)
        
        tk.Button(
            toolbar,
            text="🗑️ Очистить",
            command=self.clear_notes,
            bg='#FF5722',
            fg='white',
            font=('Arial', 10),
            padx=10
        ).pack(side='left', padx=5, pady=5)
        
        # Текстовое поле с прокруткой
        self.text_area = scrolledtext.ScrolledText(
            notes_frame,
            wrap=tk.WORD,
            font=('Consolas', 11),
            bg='#ffffff',
            fg='#000000',
            undo=True
        )
        self.text_area.pack(expand=True, fill='both', padx=10, pady=10)
        self.text_area.insert('1.0', 'Начните вводить свои заметки здесь...')
        
        # Переменная для хранения текущего файла
        self.current_file = None
        
        # Строка состояния
        self.status_bar = tk.Label(
            notes_frame,
            text="Готов к работе",
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W,
            font=('Arial', 9)
        )
        self.status_bar.pack(side='bottom', fill='x')
    
    def open_file(self):
        """Открыть текстовый файл"""
        file_path = filedialog.askopenfilename(
            title="Открыть файл",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_area.delete('1.0', tk.END)
                    self.text_area.insert('1.0', content)
                    self.current_file = file_path
                    self.status_bar.config(text=f"Открыт: {file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось открыть файл:\n{str(e)}")
    
    def save_file(self):
        """Сохранить в текущий файл или вызвать save_as"""
        if self.current_file:
            try:
                content = self.text_area.get('1.0', tk.END)
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.status_bar.config(text=f"Сохранено: {self.current_file}")
                messagebox.showinfo("Успех", "Файл успешно сохранён!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")
        else:
            self.save_file_as()
    
    def save_file_as(self):
        """Сохранить файл с выбором имени"""
        file_path = filedialog.asksaveasfilename(
            title="Сохранить как",
            defaultextension=".txt",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if file_path:
            try:
                content = self.text_area.get('1.0', tk.END)
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.current_file = file_path
                self.status_bar.config(text=f"Сохранено: {file_path}")
                messagebox.showinfo("Успех", f"Файл сохранён:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")
    
    def clear_notes(self):
        """Очистить текстовое поле"""
        if messagebox.askyesno("Подтверждение", "Очистить все заметки?"):
            self.text_area.delete('1.0', tk.END)
            self.status_bar.config(text="Текст очищен")
    
    def create_settings_tab(self):
        """Вкладка с настройками"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text='⚙️ Настройки')
        
        # Заголовок
        title = tk.Label(
            settings_frame,
            text="Настройки приложения",
            font=('Arial', 18, 'bold')
        )
        title.pack(pady=20)
        
        # Секция настроек редактора
        editor_frame = tk.LabelFrame(
            settings_frame,
            text="Настройки редактора",
            font=('Arial', 12, 'bold')
        )
        editor_frame.pack(pady=10, padx=30, fill='x')
        
        # Чекбоксы
        self.word_wrap = tk.BooleanVar(value=True)
        tk.Checkbutton(
            editor_frame,
            text="Перенос слов",
            variable=self.word_wrap,
            font=('Arial', 10)
        ).pack(anchor='w', padx=20, pady=5)
        
        self.show_line_numbers = tk.BooleanVar(value=False)
        tk.Checkbutton(
            editor_frame,
            text="Показывать номера строк",
            variable=self.show_line_numbers,
            font=('Arial', 10)
        ).pack(anchor='w', padx=20, pady=5)
        
        # Секция темы
        theme_frame = tk.LabelFrame(
            settings_frame,
            text="Тема оформления",
            font=('Arial', 12, 'bold')
        )
        theme_frame.pack(pady=10, padx=30, fill='x')
        
        self.theme = tk.StringVar(value="Светлая")
        themes = ["Светлая", "Тёмная", "Синяя"]
        
        for theme in themes:
            tk.Radiobutton(
                theme_frame,
                text=theme,
                variable=self.theme,
                value=theme,
                font=('Arial', 10)
            ).pack(anchor='w', padx=20, pady=5)
        
        # Кнопка применения
        tk.Button(
            settings_frame,
            text="Применить настройки",
            command=self.apply_settings,
            bg='#2196F3',
            fg='white',
            font=('Arial', 12, 'bold'),
            padx=20,
            pady=10
        ).pack(pady=30)
    
    def apply_settings(self):
        """Применить настройки"""
        settings_text = f"Перенос слов: {'Включён' if self.word_wrap.get() else 'Выключен'}\n"
        settings_text += f"Номера строк: {'Включены' if self.show_line_numbers.get() else 'Выключены'}\n"
        settings_text += f"Тема: {self.theme.get()}"
        messagebox.showinfo("Настройки применены", settings_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = NotebookApp(root)
    root.mainloop()