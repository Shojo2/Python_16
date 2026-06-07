import tkinter as tk
from tkinter import ttk, messagebox

class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Конвертер валют")
        self.root.geometry("500x450")
        self.root.configure(bg="#f0f0f0")
        
        self.rates = {
            ("USD", "RUB"): 92.50, ("EUR", "RUB"): 100.20, ("RUB", "USD"): 0.0108,
            ("USD", "EUR"): 0.924, ("EUR", "USD"): 1.082, ("USD", "GBP"): 0.785,
            ("GBP", "USD"): 1.274, ("USD", "JPY"): 149.50, ("JPY", "USD"): 0.00669,
            ("USD", "CNY"): 7.25, ("CNY", "USD"): 0.138, ("EUR", "GBP"): 0.857,
            ("GBP", "EUR"): 1.167, ("EUR", "JPY"): 161.80, ("RUB", "GBP"): 0.0085,
            ("RUB", "EUR"): 0.00998, ("RUB", "JPY"): 1.62, ("RUB", "CNY"): 0.078,
        }
        
        self.create_widgets()
    
    def create_widgets(self):
        title = tk.Label(self.root, text="Конвертер валют", 
                        font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#2E7D32")
        title.pack(pady=15)
        
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        tk.Label(main_frame, text="Сумма:", font=("Arial", 11), 
                bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=10)
        self.amount_entry = tk.Entry(main_frame, font=("Arial", 12), width=20)
        self.amount_entry.grid(row=0, column=1, pady=10, padx=10)
        
        tk.Label(main_frame, text="Из валюты:", font=("Arial", 11), 
                bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=10)
        self.from_currency = ttk.Combobox(main_frame, values=["USD", "EUR", "RUB", "GBP", "JPY", "CNY"], 
                                          width=17, font=("Arial", 11))
        self.from_currency.set("USD")
        self.from_currency.grid(row=1, column=1, pady=10, padx=10)
        
        tk.Label(main_frame, text="В валюту:", font=("Arial", 11), 
                bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=10)
        self.to_currency = ttk.Combobox(main_frame, values=["USD", "EUR", "RUB", "GBP", "JPY", "CNY"], 
                                        width=17, font=("Arial", 11))
        self.to_currency.set("RUB")
        self.to_currency.grid(row=2, column=1, pady=10, padx=10)
        
        convert_btn = tk.Button(main_frame, text="Конвертировать", 
                               command=self.convert, bg="#4CAF50", fg="white",
                               font=("Arial", 12), padx=20, pady=5)
        convert_btn.grid(row=3, column=0, columnspan=2, pady=20)
        
        self.result_label = tk.Label(main_frame, text="Результат: ---", 
                                    font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#1565C0")
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)
        
        swap_btn = tk.Button(main_frame, text="Обменять валюты", 
                            command=self.swap, bg="#FF9800", fg="white",
                            font=("Arial", 10))
        swap_btn.grid(row=5, column=0, columnspan=2, pady=10)
        
        self.rate_label = tk.Label(main_frame, text="Курс: ---", 
                                  font=("Arial", 9), bg="#f0f0f0", fg="gray")
        self.rate_label.grid(row=6, column=0, columnspan=2, pady=5)
    
    def get_rate(self, from_curr, to_curr):
        if from_curr == to_curr:
            return 1.0
        return self.rates.get((from_curr, to_curr), 1.0)
    
    def convert(self):
        try:
            amount = float(self.amount_entry.get())
            from_curr = self.from_currency.get()
            to_curr = self.to_currency.get()
            
            rate = self.get_rate(from_curr, to_curr)
            result = amount * rate
            
            self.result_label.config(text=f"Результат: {result:.2f} {to_curr}")
            self.rate_label.config(text=f"Курс: 1 {from_curr} = {rate:.4f} {to_curr}")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректную сумму!")
    
    def swap(self):
        from_curr = self.from_currency.get()
        to_curr = self.to_currency.get()
        self.from_currency.set(to_curr)
        self.to_currency.set(from_curr)
        self.convert()

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverter(root)
    root.mainloop()
