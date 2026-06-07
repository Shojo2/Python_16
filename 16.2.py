import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import json
import os

class NotesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Мои заметки")
        self.root.geometry("700x600")
        self.root.configure(bg="#E8F5E9")
        
        self.notes = {}
        self.notes_file = "my_notes.json"
        self.load_notes()
        self.create_widgets()
    
    def create_widgets(self):
        title = tk.Label(self.root, text="Мои заметки", 
                        font=("Arial", 18, "bold"), bg="#E8F5E9", fg="#1B5E20")
        title.pack(pady=15)
        
        main_frame = tk.Frame(self.root, bg="#E8F5E9")
        main_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        left_frame = tk.Frame(main_frame, bg="white", relief="groove", bd=2)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="Список заметок", font=("Arial", 12, "bold"), 
                bg="white").pack(pady=10)
        
        self.notes_listbox = tk.Listbox(left_frame, height=20, width=30, 
                                        font=("Arial", 10))
        self.notes_listbox.pack(pady=10, padx=10, fill="both", expand=True)
        self.notes_listbox.bind("<<ListboxSelect>>", self.on_select_note)
        
        right_frame = tk.Frame(main_frame, bg="white", relief="groove", bd=2)
        right_frame.pack(side="right", fill="both", expand=True)
        
        tk.Label(right_frame, text="Редактор заметки", font=("Arial", 12, "bold"), 
                bg="white").pack(pady=10)
        
        tk.Label(right_frame, text="Заголовок:", bg="white").pack(anchor="w", padx=10)
        self.title_entry = tk.Entry(right_frame, font=("Arial", 11), width=40)
        self.title_entry.pack(pady=5, padx=10, fill="x")
        
        tk.Label(right_frame, text="Текст заметки:", bg="white").pack(anchor="w", padx=10, pady=(10, 0))
        self.text_text = tk.Text(right_frame, height=12, width=40, font=("Arial", 10), wrap="word")
        self.text_text.pack(pady=5, padx=10, fill="both", expand=True)
        
        btn_frame = tk.Frame(right_frame, bg="white")
        btn_frame.pack(pady=15)
        
        tk.Button(btn_frame, text="Сохранить", command=self.save_note, 
                 bg="#4CAF50", fg="white", padx=15, pady=5).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Новая", command=self.new_note, 
                 bg="#2196F3", fg="white", padx=15, pady=5).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_note, 
                 bg="#f44336", fg="white", padx=15, pady=5).pack(side="left", padx=5)
        
        bottom_frame = tk.Frame(self.root, bg="#E8F5E9")
        bottom_frame.pack(side="bottom", fill="x", pady=10)
        
        self.stats_label = tk.Label(bottom_frame, text="", font=("Arial", 9), 
                                   bg="#E8F5E9", fg="gray")
        self.stats_label.pack()
        
        self.update_notes_list()
        self.update_stats()
    
    def load_notes(self):
        if os.path.exists(self.notes_file):
            try:
                with open(self.notes_file, "r", encoding="utf-8") as f:
                    self.notes = json.load(f)
            except:
                self.notes = {}
    
    def save_notes_to_file(self):
        try:
            with open(self.notes_file, "w", encoding="utf-8") as f:
                json.dump(self.notes, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def update_notes_list(self):
        self.notes_listbox.delete(0, tk.END)
        for title in sorted(self.notes.keys()):
            self.notes_listbox.insert(tk.END, title)
    
    def update_stats(self):
        count = len(self.notes)
        self.stats_label.config(text=f"Всего заметок: {count}")
    
    def save_note(self):
        title = self.title_entry.get().strip()
        text = self.text_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Ошибка", "Введите заголовок заметки!")
            return
        
        if not text:
            messagebox.showwarning("Ошибка", "Введите текст заметки!")
            return
        
        self.notes[title] = {
            "text": text,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        self.save_notes_to_file()
        self.update_notes_list()
        self.update_stats()
        messagebox.showinfo("Успех", f"Заметка '{title}' сохранена!")
        self.clear_form()
    
    def new_note(self):
        self.clear_form()
        self.title_entry.focus()
    
    def clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.text_text.delete("1.0", tk.END)
    
    def on_select_note(self, event):
        selection = self.notes_listbox.curselection()
        if selection:
            title = self.notes_listbox.get(selection[0])
            if title in self.notes:
                self.title_entry.delete(0, tk.END)
                self.title_entry.insert(0, title)
                self.text_text.delete("1.0", tk.END)
                self.text_text.insert("1.0", self.notes[title]["text"])
    
    def delete_note(self):
        selection = self.notes_listbox.curselection()
        if selection:
            title = self.notes_listbox.get(selection[0])
            reply = messagebox.askyesno("Удаление", f"Удалить заметку '{title}'?")
            if reply:
                del self.notes[title]
                self.save_notes_to_file()
                self.update_notes_list()
                self.update_stats()
                self.clear_form()
                messagebox.showinfo("Успех", "Заметка удалена!")
        else:
            messagebox.showwarning("Ошибка", "Выберите заметку для удаления!")

if __name__ == "__main__":
    root = tk.Tk()
    app = NotesApp(root)
    root.mainloop()
