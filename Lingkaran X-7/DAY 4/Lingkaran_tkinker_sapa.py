import tkinter as tk 
from tkinter import ttk 
from tkinter.messagebox import showinfo


window = tk.Tk() 
window.config(bg="white")
window.geometry ("300x200")
window.resizable(False,False)
window.title("sapa")


NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()


def tombo_click():
    pesan=f"Hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have nice day"
    showinfo(title="Hi",message=pesan)


input_frame = ttk.frame(window)
input_frame.pack(padx=10, pady=10, fill="x", expand=True)



nama_depam_label = ttk.label(input_frame, text="Nama Depan:")
nama_depam_label.pack(padx=10, fill="x", expand=True)

nama_depam_entry = ttk.Entry(input_frame, textvariable=NAMA_DEPAN)
nama_depam_entry.pack(padx=10, fill="x",expand=True)

nama_belakang_label = ttk.Label(input_frame,text="Nama Belakang:")
nama_belakang_label.pack(padx=10, fill="x", expand=True)

nama_belakang_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(padx=10, fill="x", expand=True)

tombol= ttk.Button(input_frame,text="sapa!", command=tombo_click)
tombol.pack(fill='x',expand=True,padx=10,pady=10)

window.mainloop()
