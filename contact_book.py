import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk


class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#222831")  # Dark background

        self.contacts = []  # List to store contacts

        # Title
        tk.Label(root, text="📒 Contact Book", font=("Arial", 20, "bold"),
                 bg="#222831", fg="#FFD700").pack(pady=10)

        # Treeview for contact list
        self.tree = ttk.Treeview(root, columns=("Name", "Phone", "Email", "Address"), show="headings")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Address", text="Address")
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#222831")
        btn_frame.pack(pady=10)

        btn_style = {"width": 12, "height": 1, "font": ("Arial", 11, "bold"), "bd": 3, "relief": "raised"}

        tk.Button(btn_frame, text="Add", command=self.add_contact,
                  bg="#4CAF50", fg="white", activebackground="#45A049", **btn_style).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="View All", command=self.view_contacts,
                  bg="#1E90FF", fg="white", activebackground="#4682B4", **btn_style).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Search", command=self.search_contact,
                  bg="#FFA500", fg="white", activebackground="#FF8C00", **btn_style).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Update", command=self.update_contact,
                  bg="#8A2BE2", fg="white", activebackground="#6A5ACD", **btn_style).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_contact,
                  bg="#FF4C4C", fg="white", activebackground="#FF0000", **btn_style).grid(row=0, column=4, padx=5)

    def add_contact(self):
        name = simpledialog.askstring("Input", "Enter Name:")
        phone = simpledialog.askstring("Input", "Enter Phone:")
        email = simpledialog.askstring("Input", "Enter Email:")
        address = simpledialog.askstring("Input", "Enter Address:")

        if name and phone:
            self.contacts.append({"Name": name, "Phone": phone, "Email": email, "Address": address})
            messagebox.showinfo("Success", "Contact added successfully!")
            self.view_contacts()
        else:
            messagebox.showerror("Error", "Name and Phone are required!")

    def view_contacts(self):
        self.tree.delete(*self.tree.get_children())
        for contact in self.contacts:
            self.tree.insert("", "end", values=(contact["Name"], contact["Phone"], contact["Email"], contact["Address"]))

    def search_contact(self):
        search_term = simpledialog.askstring("Search", "Enter Name or Phone to search:")
        if not search_term:
            return

        self.tree.delete(*self.tree.get_children())
        found = False
        for contact in self.contacts:
            if search_term.lower() in contact["Name"].lower() or search_term in contact["Phone"]:
                self.tree.insert("", "end", values=(contact["Name"], contact["Phone"], contact["Email"], contact["Address"]))
                found = True

        if not found:
            messagebox.showinfo("Not Found", "No matching contact found!")

    def update_contact(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a contact to update.")
            return

        contact_index = self.tree.index(selected_item)
        contact = self.contacts[contact_index]

        name = simpledialog.askstring("Update", "Enter Name:", initialvalue=contact["Name"])
        phone = simpledialog.askstring("Update", "Enter Phone:", initialvalue=contact["Phone"])
        email = simpledialog.askstring("Update", "Enter Email:", initialvalue=contact["Email"])
        address = simpledialog.askstring("Update", "Enter Address:", initialvalue=contact["Address"])

        if name and phone:
            self.contacts[contact_index] = {"Name": name, "Phone": phone, "Email": email, "Address": address}
            messagebox.showinfo("Success", "Contact updated successfully!")
            self.view_contacts()
        else:
            messagebox.showerror("Error", "Name and Phone are required!")

    def delete_contact(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a contact to delete.")
            return

        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this contact?")
        if confirm:
            contact_index = self.tree.index(selected_item)
            del self.contacts[contact_index]
            messagebox.showinfo("Deleted", "Contact deleted successfully!")
            self.view_contacts()


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()
