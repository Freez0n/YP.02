import tkinter as tk
from tkinter import messagebox
from db import Database
from ticket_service import TicketService

db = Database()
service = TicketService(db)

def create_ticket():
    name = entry_name.get()
    email = entry_email.get()
    title = entry_title.get()
    description = text_description.get("1.0", tk.END).strip()

    if not name or not email or not title:
        messagebox.showerror("Ошибка", "Заполните все обязательные поля")
        return

    user_id = service.create_user(name, email)
    ticket_id = service.create_ticket(user_id, title, description)

    messagebox.showinfo("Успех", f"Заявка создана (ID: {ticket_id})")
    clear_fields()
    load_tickets()

def load_tickets():
    listbox.delete(0, tk.END)
    tickets = service.get_all_tickets()
    for t in tickets:
        listbox.insert(
            tk.END,
            f"ID {t['id']} | {t['title']} | {t['status']}"
        )

def close_ticket():
    selection = listbox.curselection()
    if not selection:
        return
    item = listbox.get(selection[0])
    ticket_id = int(item.split()[1])
    service.update_status(ticket_id, "Закрыт")
    load_tickets()

def clear_fields():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    text_description.delete("1.0", tk.END)

root = tk.Tk()
root.title("Служба технической поддержки")
root.geometry("600x500")

frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Имя").grid(row=0, column=0)
entry_name = tk.Entry(frame_form, width=30)
entry_name.grid(row=0, column=1)

tk.Label(frame_form, text="Email").grid(row=1, column=0)
entry_email = tk.Entry(frame_form, width=30)
entry_email.grid(row=1, column=1)

tk.Label(frame_form, text="Заголовок").grid(row=2, column=0)
entry_title = tk.Entry(frame_form, width=30)
entry_title.grid(row=2, column=1)

tk.Label(frame_form, text="Описание").grid(row=3, column=0)
text_description = tk.Text(frame_form, width=30, height=5)
text_description.grid(row=3, column=1)

btn_create = tk.Button(root, text="Создать заявку", command=create_ticket)
btn_create.pack(pady=5)

frame_list = tk.Frame(root)
frame_list.pack(pady=10)

listbox = tk.Listbox(frame_list, width=70)
listbox.pack()

btn_close = tk.Button(root, text="Закрыть заявку", command=close_ticket)
btn_close.pack(pady=5)

load_tickets()
root.mainloop()
