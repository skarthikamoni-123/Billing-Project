import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import random

root = tk.Tk()
root.title("Supermarket Billing System")

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = min(1000, screen_width - 40)
window_height = min(700, screen_height - 80)
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.minsize(600, 450)
root.configure(bg="#F1EDFA")

GST_RATE = 0.05
last_receipt = ""

BG = "#F1EDFA"
PURPLE = "#39265E"
LIGHT_PURPLE = "#E7DFF5"
WHITE = "#FFFFFF"
GREEN = "#16834A"
TEXT = "#29213D"

cosmetics = {"Bath Soap": 40, "Shampoo": 120, "Face Wash": 150, "Toothpaste": 90, "Hair Oil": 110, "Body Lotion": 180, "Face Cream": 220, "Perfume": 350, "Sunscreen": 250, "Hand Wash": 85}

grocery = {"Rice": 60, "Wheat Flour": 50, "Sugar": 45, "Cooking Oil": 160, "Salt": 25, "Toor Dal": 110, "Milk": 30, "Tea Powder": 140, "Coffee Powder": 180, "Biscuits": 30}

others = {"Coca Cola": 50, "Orange Juice": 40, "Chocolate": 30, "Potato Chips": 20, "Noodles": 15, "Bread": 40, "Butter": 55, "Cheese": 100, "Ice Cream": 60, "Cookies": 45}

groups = {"Cosmetics": (cosmetics, {}), "Grocery": (grocery, {}), "Others": (others, {})}
category_labels = {}

heading = tk.Frame(root, bg=PURPLE, height=65)
heading.pack(fill="x")
tk.Label(heading, text="SUPERMARKET BILLING SYSTEM", font=("Arial", 20, "bold"), bg=PURPLE, fg=WHITE).pack(pady=15)

customer_frame = tk.Frame(root, bg=BG)
customer_frame.pack(fill="x", padx=15, pady=8)

tk.Label(customer_frame, text="Customer Name:", font=("Arial", 10, "bold"), bg=BG, fg=TEXT).grid(row=0, column=0, padx=5, pady=5)
customer_name = tk.Entry(customer_frame, font=("Arial", 10), width=18)
customer_name.grid(row=0, column=1, padx=5)

tk.Label(customer_frame, text="Phone Number:", font=("Arial", 10, "bold"), bg=BG, fg=TEXT).grid(row=0, column=2, padx=5)
phone_number = tk.Entry(customer_frame, font=("Arial", 10), width=15)
phone_number.grid(row=0, column=3, padx=5)

bill_number = random.randint(1000, 9999)
bill_number_label = tk.Label(customer_frame, text=f"Bill No: {bill_number}", font=("Arial", 10, "bold"), bg=BG, fg=PURPLE)
bill_number_label.grid(row=0, column=4, padx=10)

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=12, pady=5)
main_frame.grid_columnconfigure(0, weight=3)
main_frame.grid_columnconfigure(1, weight=2)
main_frame.grid_rowconfigure(0, weight=1)

product_outer = tk.Frame(main_frame, bg=WHITE)
product_outer.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
tk.Label(product_outer, text="PRODUCT DETAILS", font=("Arial", 14, "bold"), bg=WHITE, fg=PURPLE).pack(pady=8)

canvas_frame = tk.Frame(product_outer, bg=WHITE)
canvas_frame.pack(fill="both", expand=True, padx=5, pady=5)

product_canvas = tk.Canvas(canvas_frame, bg=WHITE, highlightthickness=0)
scrollbar = tk.Scrollbar(canvas_frame, orient="vertical", command=product_canvas.yview)
scrollable_frame = tk.Frame(product_canvas, bg=WHITE)

scrollable_frame.bind("<Configure>", lambda event: product_canvas.configure(scrollregion=product_canvas.bbox("all")))

canvas_window = product_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
product_canvas.configure(yscrollcommand=scrollbar.set)
product_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

def resize_product_frame(event):
    product_canvas.itemconfig(canvas_window, width=event.width)

product_canvas.bind("<Configure>", resize_product_frame)

def mouse_scroll(event):
    product_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

def enable_mousewheel(event):
    product_canvas.bind_all("<MouseWheel>", mouse_scroll)

def disable_mousewheel(event):
    product_canvas.unbind_all("<MouseWheel>")

product_canvas.bind("<Enter>", enable_mousewheel)
product_canvas.bind("<Leave>", disable_mousewheel)

def create_category(title, products, entries):
    category_frame = tk.LabelFrame(scrollable_frame, text=title, font=("Arial", 12, "bold"), bg=LIGHT_PURPLE, fg=PURPLE, padx=8, pady=5)
    category_frame.pack(fill="x", padx=8, pady=8)

    tk.Label(category_frame, text="Product", font=("Arial", 10, "bold"), bg=LIGHT_PURPLE, fg=TEXT).grid(row=0, column=0, sticky="w", padx=5)
    tk.Label(category_frame, text="Price (Rs.)", font=("Arial", 10, "bold"), bg=LIGHT_PURPLE, fg=TEXT).grid(row=0, column=1, padx=5)
    tk.Label(category_frame, text="Quantity", font=("Arial", 10, "bold"), bg=LIGHT_PURPLE, fg=TEXT).grid(row=0, column=2, padx=5)

    for row, (product, price) in enumerate(products.items(), start=1):
        tk.Label(category_frame, text=product, font=("Arial", 10), bg=LIGHT_PURPLE, fg=TEXT).grid(row=row, column=0, sticky="w", padx=5, pady=3)
        tk.Label(category_frame, text=f"Rs. {price}", font=("Arial", 10), bg=LIGHT_PURPLE, fg=TEXT).grid(row=row, column=1, padx=5)
        entry = tk.Entry(category_frame, width=7, justify="center", font=("Arial", 10))
        entry.insert(0, "0")
        entry.grid(row=row, column=2, padx=5, pady=3)
        entries[product] = entry

    summary_frame = tk.Frame(category_frame, bg=LIGHT_PURPLE)
    summary_frame.grid(row=len(products) + 1, column=0, columnspan=3, sticky="ew", padx=5, pady=(10, 3))

    subtotal_label = tk.Label(summary_frame, text="Subtotal: Rs. 0.00", font=("Arial", 10, "bold"), bg=LIGHT_PURPLE, fg=PURPLE)
    subtotal_label.pack(anchor="w", pady=2)

    gst_label = tk.Label(summary_frame, text="GST (5%): Rs. 0.00", font=("Arial", 10, "bold"), bg=LIGHT_PURPLE, fg=PURPLE)
    gst_label.pack(anchor="w", pady=2)

    category_labels[title] = {"subtotal": subtotal_label, "gst": gst_label}

for category, (products, entries) in groups.items():
    create_category(category, products, entries)

receipt_frame = tk.Frame(main_frame, bg=WHITE)
receipt_frame.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

tk.Label(receipt_frame, text="BILL RECEIPT", font=("Arial", 14, "bold"), bg=WHITE, fg=PURPLE).pack(pady=8)

receipt_text = tk.Text(receipt_frame, font=("Courier New", 9), bg="#FAF9FC", fg=TEXT, wrap="none", relief="solid", bd=1)
receipt_text.pack(fill="both", expand=True, padx=8, pady=5)

def show_empty_receipt():
    receipt_text.config(state="normal")
    receipt_text.delete("1.0", tk.END)
    receipt_text.insert("1.0", "          SUPERMARKET BILL\n================================\nCustomer: \nPhone:    \n================================\nProduct       Qty    Amount\n================================\n")
    receipt_text.config(state="disabled")

show_empty_receipt()

def generate_bill():
    global last_receipt
    name = customer_name.get().strip()
    phone = phone_number.get().strip()

    if not name:
        messagebox.showwarning("Input Error", "Please enter customer name.")
        return

    receipt_items = []
    category_totals = {}
    category_taxes = {}

    try:
        for category, (products, entries) in groups.items():
            category_subtotal = 0
            for product, price in products.items():
                quantity_text = entries[product].get().strip()
                quantity = int(quantity_text)
                if quantity < 0:
                    raise ValueError
                if quantity > 0:
                    amount = price * quantity
                    category_subtotal += amount
                    receipt_items.append((category, product, price, quantity, amount))
            category_gst = category_subtotal * GST_RATE
            category_totals[category] = category_subtotal
            category_taxes[category] = category_gst

    except ValueError:
        messagebox.showerror("Invalid Quantity", "Please enter valid non-negative whole numbers.")
        return

    if not receipt_items:
        messagebox.showwarning("No Products", "Please enter quantity for at least one product.")
        return

    for category in groups:
        category_labels[category]["subtotal"].config(text=f"Subtotal: Rs. {category_totals[category]:.2f}")
        category_labels[category]["gst"].config(text=f"GST (5%): Rs. {category_taxes[category]:.2f}")

    subtotal = sum(category_totals.values())
    total_gst = sum(category_taxes.values())
    grand_total = subtotal + total_gst
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    receipt = ""
    receipt += "       SUPERMARKET BILL\n"
    receipt += "================================\n"
    receipt += f"Bill No : {bill_number}\n"
    receipt += f"Date    : {current_time}\n"
    receipt += f"Customer: {name}\n"
    receipt += f"Phone   : {phone}\n"
    receipt += "================================\n"
    receipt += "Product       Qty    Amount\n"
    receipt += "--------------------------------\n"

    for category, product, price, quantity, amount in receipt_items:
        receipt += f"{product[:12]:12} {quantity:3} {amount:10.2f}\n"

    receipt += "================================\n"
    receipt += "CATEGORY-WISE SUMMARY\n"
    receipt += "--------------------------------\n"

    for category in groups:
        receipt += f"{category} Subtotal: Rs. {category_totals[category]:.2f}\n"
        receipt += f"{category} GST (5%): Rs. {category_taxes[category]:.2f}\n"

    receipt += "================================\n"
    receipt += f"Total Subtotal: Rs. {subtotal:.2f}\n"
    receipt += f"Total GST     : Rs. {total_gst:.2f}\n"
    receipt += "================================\n"
    receipt += f"GRAND TOTAL   : Rs. {grand_total:.2f}\n"
    receipt += "================================\n"
    receipt += "       THANK YOU! VISIT AGAIN\n"

    last_receipt = receipt
    receipt_text.config(state="normal")
    receipt_text.delete("1.0", tk.END)
    receipt_text.insert("1.0", receipt)
    receipt_text.config(state="disabled")

    messagebox.showinfo("Success", f"Bill generated successfully!\nGrand Total: Rs. {grand_total:.2f}")

def download_receipt():
    if not last_receipt:
        messagebox.showwarning("No Receipt", "Please generate the bill first.")
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")], title="Save Receipt")

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(last_receipt)
        messagebox.showinfo("Downloaded", "Receipt downloaded successfully!")

def clear_bill():
    global last_receipt, bill_number
    customer_name.delete(0, tk.END)
    phone_number.delete(0, tk.END)

    for category, (products, entries) in groups.items():
        for product, entry in entries.items():
            entry.delete(0, tk.END)
            entry.insert(0, "0")
        category_labels[category]["subtotal"].config(text="Subtotal: Rs. 0.00")
        category_labels[category]["gst"].config(text="GST (5%): Rs. 0.00")

    show_empty_receipt()
    last_receipt = ""
    bill_number = random.randint(1000, 9999)
    bill_number_label.config(text=f"Bill No: {bill_number}")

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(fill="x", padx=10, pady=10)

tk.Button(button_frame, text="GENERATE BILL", font=("Arial", 10, "bold"), bg=GREEN, fg=WHITE, activebackground="#116B3D", width=16, command=generate_bill, relief="flat", cursor="hand2").pack(side="left", expand=True, padx=5)

tk.Button(button_frame, text="DOWNLOAD RECEIPT", font=("Arial", 10, "bold"), bg=PURPLE, fg=WHITE, activebackground="#4A1C9F", width=18, command=download_receipt, relief="flat", cursor="hand2").pack(side="left", expand=True, padx=5)

tk.Button(button_frame, text="CLEAR", font=("Arial", 10, "bold"), bg="#D97706", fg=WHITE, activebackground="#B45309", width=12, command=clear_bill, relief="flat", cursor="hand2").pack(side="left", expand=True, padx=5)

tk.Button(button_frame, text="EXIT", font=("Arial", 10, "bold"), bg="#C0392B", fg=WHITE, activebackground="#922B21", width=12, command=root.destroy, relief="flat", cursor="hand2").pack(side="left", expand=True, padx=5)
root.mainloop()
