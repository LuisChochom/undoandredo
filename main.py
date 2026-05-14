import tkinter as tk
from tkinter import messagebox
from editor import ActionManager

class EditorUI:
    def __init__(self, root):
        self.manager = ActionManager()
        self.root = root
        self.root.title("Python Undo/Redo System")
        self.root.geometry("400x450")

        # UI Elements
        tk.Label(root, text="Texto Actual:", font=('Arial', 10, 'bold')).pack(pady=5)
        self.state_label = tk.Label(root, text="[Vacío]", fg="blue", font=('Arial', 12))
        self.state_label.pack(pady=5)

        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Agregar", command=self.add_action).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Undo", command=self.undo).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Redo", command=self.redo).grid(row=0, column=2, padx=5)

        # History List
        tk.Label(root, text="Historial (Undo Stack):").pack()
        self.history_listbox = tk.Listbox(root, width=40, height=10)
        self.history_listbox.pack(pady=10)

    def update_ui(self):
        self.state_label.config(text=self.manager.current_state if self.manager.current_state else "[Vacío]")
        self.history_listbox.delete(0, tk.END)
        for item in reversed(self.manager.get_history_list()):
            self.history_listbox.insert(tk.END, item)

    def add_action(self):
        success, msg = self.manager.execute_action(self.entry.get())
        if success:
            self.entry.delete(0, tk.END)
            self.update_ui()
        else:
            messagebox.showwarning("Aviso", msg)

    def undo(self):
        success, msg = self.manager.undo()
        if not success: messagebox.showinfo("Info", msg)
        self.update_ui()

    def redo(self):
        success, msg = self.manager.redo()
        if not success: messagebox.showinfo("Info", msg)
        self.update_ui()

if __name__ == "__main__":
    root = tk.Tk()
    app = EditorUI(root)
    root.mainloop()


