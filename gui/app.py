import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

from processing import load_and_clean, plot_charts

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Personal Finance Tracker')
        self.geometry('900x600')
        self.open_btn = tk.Button(self, text='Open CSV', command=self.open_file); self.open_btn.pack(pady=10)
        self.summary_label = tk.Label(self, text='Load a CSV to see summary charts', font=('Arial', 12)); self.summary_label.pack(pady=5)
        self.img_label1 = tk.Label(self); self.img_label1.pack(pady=5)
        self.img_label2 = tk.Label(self); self.img_label2.pack(pady=5)

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[('CSV files', '*.csv')])
        if not path: return
        try:
            df = load_and_clean(path)
            result = plot_charts(df)
            self.summary_label.config(text=f"Income: ${result['income_total']:.2f} | Expenses: ${result['expense_total']:.2f} | Savings: ${result['savings_total']:.2f}")
            self.show_image(result['charts']['by_category'], self.img_label1)
            self.show_image(result['charts']['by_month'], self.img_label2)
            messagebox.showinfo('Success', f"Outputs saved to {os.path.dirname(result['cleaned_csv'])}")
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def show_image(self, path, label):
        if not path or not os.path.exists(path):
            label.config(image='', text='(chart not available)'); return
        img = Image.open(path).resize((800, 300))
        photo = ImageTk.PhotoImage(img)
        label.image = photo
        label.config(image=photo)

if __name__ == '__main__':
    App().mainloop()
