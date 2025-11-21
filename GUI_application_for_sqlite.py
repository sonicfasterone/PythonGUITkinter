import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import sqlite3
import os

class SQLiteGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SQLite Database Manager")
        self.root.geometry("900x600")
        
        self.db_connection = None
        self.current_db = None
        
        self.create_widgets()
        
    def create_widgets(self):
        # Верхняя панель инструментов
        toolbar = tk.Frame(self.root, bg='#2c3e50', height=50)
        toolbar.pack(side='top', fill='x')
        toolbar.pack_propagate(False)
        
        tk.Button(
            toolbar,
            text="📂 Открыть БД",
            command=self.open_database,
            bg='#3498db',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=10
        ).pack(side='left', padx=5, pady=10)
        
        tk.Button(
            toolbar,
            text="➕ Создать БД",
            command=self.create_database,
            bg='#2ecc71',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=10
        ).pack(side='left', padx=5, pady=10)
        
        tk.Button(
            toolbar,
            text="🔄 Обновить",
            command=self.refresh_tables,
            bg='#f39c12',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=10
        ).pack(side='left', padx=5, pady=10)
        
        self.db_label = tk.Label(
            toolbar,
            text="База данных не подключена",
            bg='#2c3e50',
            fg='#ecf0f1',
            font=('Arial', 10)
        )
        self.db_label.pack(side='left', padx=20)
        
        # Главный контейнер с разделителем
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Левая панель - список таблиц
        left_frame = ttk.LabelFrame(main_paned, text="📊 Таблицы", padding=10)
        main_paned.add(left_frame, weight=1)
        
        # Список таблиц
        self.tables_listbox = tk.Listbox(
            left_frame,
            font=('Arial', 10),
            bg='#ecf0f1',
            selectmode=tk.SINGLE
        )
        self.tables_listbox.pack(fill='both', expand=True)
        self.tables_listbox.bind('<<ListboxSelect>>', self.on_table_select)
        
        # Кнопки управления таблицами
        tables_btn_frame = tk.Frame(left_frame, bg='#ecf0f1')
        tables_btn_frame.pack(fill='x', pady=(10, 0))
        
        tk.Button(
            tables_btn_frame,
            text="➕ Создать",
            command=self.create_table_dialog,
            bg='#27ae60',
            fg='white',
            font=('Arial', 9)
        ).pack(side='left', padx=2)
        
        tk.Button(
            tables_btn_frame,
            text="🗑️ Удалить",
            command=self.delete_table,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 9)
        ).pack(side='left', padx=2)
        
        # Правая панель - вкладки
        right_frame = ttk.Frame(main_paned)
        main_paned.add(right_frame, weight=3)
        
        # Notebook для вкладок
        self.notebook = ttk.Notebook(right_frame)
        self.notebook.pack(fill='both', expand=True)
        
        # Вкладка 1: Просмотр данных
        self.data_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.data_frame, text='📋 Данные')
        
        # Treeview для отображения данных
        tree_scroll_y = ttk.Scrollbar(self.data_frame)
        tree_scroll_y.pack(side='right', fill='y')
        
        tree_scroll_x = ttk.Scrollbar(self.data_frame, orient='horizontal')
        tree_scroll_x.pack(side='bottom', fill='x')
        
        self.data_tree = ttk.Treeview(
            self.data_frame,
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set
        )
        self.data_tree.pack(fill='both', expand=True)
        
        tree_scroll_y.config(command=self.data_tree.yview)
        tree_scroll_x.config(command=self.data_tree.xview)
        
        # Кнопки управления данными
        data_btn_frame = tk.Frame(self.data_frame)
        data_btn_frame.pack(fill='x', pady=5)
        
        tk.Button(
            data_btn_frame,
            text="➕ Добавить запись",
            command=self.add_record_dialog,
            bg='#3498db',
            fg='white',
            font=('Arial', 9)
        ).pack(side='left', padx=5)
        
        tk.Button(
            data_btn_frame,
            text="🗑️ Удалить запись",
            command=self.delete_record,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 9)
        ).pack(side='left', padx=5)
        
        # Вкладка 2: SQL запросы
        self.query_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.query_frame, text='💻 SQL Запросы')
        
        # Поле ввода SQL
        tk.Label(
            self.query_frame,
            text="Введите SQL запрос:",
            font=('Arial', 10, 'bold')
        ).pack(anchor='w', padx=5, pady=5)
        
        self.sql_text = scrolledtext.ScrolledText(
            self.query_frame,
            height=8,
            font=('Courier New', 10)
        )
        self.sql_text.pack(fill='x', padx=5, pady=5)
        
        # Кнопки выполнения
        query_btn_frame = tk.Frame(self.query_frame)
        query_btn_frame.pack(fill='x', padx=5, pady=5)
        
        tk.Button(
            query_btn_frame,
            text="▶️ Выполнить",
            command=self.execute_query,
            bg='#27ae60',
            fg='white',
            font=('Arial', 10, 'bold'),
            padx=20
        ).pack(side='left', padx=5)
        
        tk.Button(
            query_btn_frame,
            text="🗑️ Очистить",
            command=lambda: self.sql_text.delete('1.0', tk.END),
            bg='#95a5a6',
            fg='white',
            font=('Arial', 10)
        ).pack(side='left', padx=5)
        
        # Результаты запроса
        tk.Label(
            self.query_frame,
            text="Результат:",
            font=('Arial', 10, 'bold')
        ).pack(anchor='w', padx=5, pady=(10, 5))
        
        self.query_result = scrolledtext.ScrolledText(
            self.query_frame,
            height=12,
            font=('Courier New', 9),
            bg='#f8f9fa'
        )
        self.query_result.pack(fill='both', expand=True, padx=5, pady=5)
        
    def open_database(self):
        """Открыть существующую базу данных"""
        file_path = filedialog.askopenfilename(
            title="Открыть базу данных",
            filetypes=[("SQLite Database", "*.db *.sqlite"), ("Все файлы", "*.*")]
        )
        if file_path:
            try:
                if self.db_connection:
                    self.db_connection.close()
                
                self.db_connection = sqlite3.connect(file_path)
                self.current_db = file_path
                self.db_label.config(text=f"📁 {os.path.basename(file_path)}")
                self.refresh_tables()
                messagebox.showinfo("Успех", f"База данных открыта:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось открыть БД:\n{str(e)}")
    
    def create_database(self):
        """Создать новую базу данных"""
        file_path = filedialog.asksaveasfilename(
            title="Создать базу данных",
            defaultextension=".db",
            filetypes=[("SQLite Database", "*.db"), ("Все файлы", "*.*")]
        )
        if file_path:
            try:
                if self.db_connection:
                    self.db_connection.close()
                
                self.db_connection = sqlite3.connect(file_path)
                self.current_db = file_path
                self.db_label.config(text=f"📁 {os.path.basename(file_path)}")
                self.refresh_tables()
                messagebox.showinfo("Успех", f"База данных создана:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось создать БД:\n{str(e)}")
    
    def refresh_tables(self):
        """Обновить список таблиц"""
        if not self.db_connection:
            messagebox.showwarning("Предупреждение", "Сначала откройте или создайте базу данных")
            return
        
        self.tables_listbox.delete(0, tk.END)
        
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
            tables = cursor.fetchall()
            
            for table in tables:
                self.tables_listbox.insert(tk.END, table[0])
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить таблицы:\n{str(e)}")
    
    def on_table_select(self, event):
        """Обработка выбора таблицы"""
        selection = self.tables_listbox.curselection()
        if not selection:
            return
        
        table_name = self.tables_listbox.get(selection[0])
        self.load_table_data(table_name)
    
    def load_table_data(self, table_name):
        """Загрузить данные таблицы"""
        if not self.db_connection:
            return
        
        try:
            # Очистить предыдущие данные
            self.data_tree.delete(*self.data_tree.get_children())
            
            # Получить данные
            cursor = self.db_connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name}")
            rows = cursor.fetchall()
            
            # Получить названия колонок
            column_names = [description[0] for description in cursor.description]
            
            # Настроить колонки
            self.data_tree['columns'] = column_names
            self.data_tree['show'] = 'headings'
            
            for col in column_names:
                self.data_tree.heading(col, text=col)
                self.data_tree.column(col, width=100)
            
            # Вставить данные
            for row in rows:
                self.data_tree.insert('', 'end', values=row)
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить данные:\n{str(e)}")
    
    def create_table_dialog(self):
        """Диалог создания таблицы"""
        if not self.db_connection:
            messagebox.showwarning("Предупреждение", "Сначала откройте или создайте базу данных")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Создать таблицу")
        dialog.geometry("400x300")
        
        tk.Label(dialog, text="Название таблицы:", font=('Arial', 10)).pack(pady=10)
        table_name_entry = tk.Entry(dialog, font=('Arial', 10), width=30)
        table_name_entry.pack(pady=5)
        
        tk.Label(dialog, text="SQL для создания:", font=('Arial', 10)).pack(pady=10)
        sql_text = scrolledtext.ScrolledText(dialog, height=8, width=45)
        sql_text.pack(pady=5, padx=10)
        sql_text.insert('1.0', 'CREATE TABLE table_name (\n    id INTEGER PRIMARY KEY,\n    name TEXT NOT NULL\n);')
        
        def create():
            sql = sql_text.get('1.0', tk.END).strip()
            try:
                cursor = self.db_connection.cursor()
                cursor.execute(sql)
                self.db_connection.commit()
                self.refresh_tables()
                messagebox.showinfo("Успех", "Таблица создана!")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось создать таблицу:\n{str(e)}")
        
        tk.Button(dialog, text="Создать", command=create, bg='#27ae60', fg='white', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def delete_table(self):
        """Удалить таблицу"""
        selection = self.tables_listbox.curselection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите таблицу для удаления")
            return
        
        table_name = self.tables_listbox.get(selection[0])
        
        if messagebox.askyesno("Подтверждение", f"Удалить таблицу '{table_name}'?"):
            try:
                cursor = self.db_connection.cursor()
                cursor.execute(f"DROP TABLE {table_name}")
                self.db_connection.commit()
                self.refresh_tables()
                self.data_tree.delete(*self.data_tree.get_children())
                messagebox.showinfo("Успех", "Таблица удалена!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось удалить таблицу:\n{str(e)}")
    
    def add_record_dialog(self):
        """Диалог добавления записи"""
        selection = self.tables_listbox.curselection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите таблицу")
            return
        
        table_name = self.tables_listbox.get(selection[0])
        
        # Получить структуру таблицы
        cursor = self.db_connection.cursor()
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Добавить запись в {table_name}")
        dialog.geometry("400x400")
        
        entries = {}
        
        for col in columns:
            col_name = col[1]
            tk.Label(dialog, text=f"{col_name}:", font=('Arial', 10)).pack(pady=5)
            entry = tk.Entry(dialog, font=('Arial', 10), width=30)
            entry.pack(pady=5)
            entries[col_name] = entry
        
        def insert():
            values = [entries[col[1]].get() for col in columns]
            placeholders = ','.join(['?' for _ in columns])
            column_names = ','.join([col[1] for col in columns])
            
            try:
                cursor = self.db_connection.cursor()
                cursor.execute(f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})", values)
                self.db_connection.commit()
                self.load_table_data(table_name)
                messagebox.showinfo("Успех", "Запись добавлена!")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось добавить запись:\n{str(e)}")
        
        tk.Button(dialog, text="Добавить", command=insert, bg='#3498db', fg='white', font=('Arial', 10, 'bold')).pack(pady=20)
    
    def delete_record(self):
        """Удалить выбранную запись"""
        selected = self.data_tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите запись для удаления")
            return
        
        messagebox.showinfo("Информация", "Для удаления записей используйте SQL запросы во вкладке 'SQL Запросы'")
    
    def execute_query(self):
        """Выполнить SQL запрос"""
        if not self.db_connection:
            messagebox.showwarning("Предупреждение", "Сначала откройте или создайте базу данных")
            return
        
        query = self.sql_text.get('1.0', tk.END).strip()
        if not query:
            messagebox.showwarning("Предупреждение", "Введите SQL запрос")
            return
        
        self.query_result.delete('1.0', tk.END)
        
        try:
            cursor = self.db_connection.cursor()
            cursor.execute(query)
            
            # Если это SELECT запрос
            if query.upper().startswith('SELECT'):
                rows = cursor.fetchall()
                if rows:
                    # Заголовки
                    headers = [desc[0] for desc in cursor.description]
                    self.query_result.insert('1.0', ' | '.join(headers) + '\n')
                    self.query_result.insert('2.0', '-' * 80 + '\n')
                    
                    # Данные
                    for row in rows:
                        self.query_result.insert(tk.END, ' | '.join(map(str, row)) + '\n')
                    
                    self.query_result.insert(tk.END, f"\n✅ Найдено записей: {len(rows)}")
                else:
                    self.query_result.insert('1.0', "Результатов нет")
            else:
                # Для INSERT, UPDATE, DELETE
                self.db_connection.commit()
                self.query_result.insert('1.0', f"✅ Запрос выполнен успешно!\nИзменено строк: {cursor.rowcount}")
                self.refresh_tables()
                
                # Обновить данные таблицы если она выбрана
                selection = self.tables_listbox.curselection()
                if selection:
                    table_name = self.tables_listbox.get(selection[0])
                    self.load_table_data(table_name)
            
        except Exception as e:
            self.query_result.insert('1.0', f"❌ Ошибка:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SQLiteGUI(root)
    root.mainloop()