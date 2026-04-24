import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class InventorySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Manager")
        
        # Setup Database
        self.conn = sqlite3.connect("inventory.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS inventory (id INTEGER PRIMARY KEY, name TEXT, price REAL, qty INTEGER)")
        
        # GUI Elements (Labels, Entries, Buttons, Treeview)
        # Use self.tree = ttk.Treeview(root, columns=(...)) to display items
        
    def add_item(self):
        # SQL logic: INSERT INTO inventory VALUES (...)
        pass

    def delete_item(self):
        # SQL logic: DELETE FROM inventory WHERE id = ?
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = InventorySystem(root)
    root.mainloop()
