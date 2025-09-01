import tkinter as tk

root = tk.Tk()
root.title('Lista de Tareas')


# Etiqueta de título
title_label = tk.Label(root, text="Lista de Tareas")
title_label.pack()

# Cuadro de entrada para agregar tarea
task_entry = tk.Entry(root)
task_entry.pack()

# Botón para agregar tarea
add_button = tk.Button(root, text="Agregar Tarea")
add_button.pack()

# Lista de tareas
tasks_listbox = tk.Listbox(root)
tasks_listbox.pack()

# Botón para eliminar tarea seleccionada
delete_button = tk.Button(root, text="Eliminar Tarea")
delete_button.pack()

#Botón para buscar tareas
search_button = tk.Button(root, text= "Buscar Tarea")
search_button.pack()

def add_task():
    task = task_entry.get()
    tasks_listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)

def delete_task():
    selected_task_index = tasks_listbox.curselection()
    if selected_task_index:
        tasks_listbox.delete(selected_task_index)


def complete_task():
    selected_task_index =tasks_listbox.curselection()
    if selected_task_index:
        tasks_listbox.complete(selected_task_index)

add_button.config(command=add_task)
delete_button.config(command=delete_task)

def complete_task():
    selected_task_index = tasks_listbox.curselection()
    if selected_task_index:
        tasks_listbox.itemconfig(selected_task_index, {'fg': 'blue'})  # Cambiar el color de la tarea completada

complete_button = tk.Button(root, text="Completado", command=complete_task)
complete_button.pack()

root.mainloop()
