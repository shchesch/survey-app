from tkinter import *
from tkinter import ttk
root = Tk()
root.title('Турнир знатоков - Опросник')

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = screen_width // 2
window_height = screen_height // 2

root.geometry(f'{window_width}x{window_height}')
root.resizable(False, False)
root.iconbitmap(default='favicon.ico')

text = Text(root, font=('Consolas', 12), wrap=('word'))
text.pack(fill='x', expand=True, padx=10, pady=10)

panel = Frame(root)
panel.pack(fill='x', padx=10)

root.mainloop()