import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from typing import List

import expense_manager as em

# Optional matplotlib support for pie chart
try:
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False


class ExpenseTrackerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("950x620")
        self.root.minsize(850, 550)

        self.current_file = em.DEFAULT_CSV_FILE
        self.expenses: List[em.Expense] = em.load_expenses(self.current_file)
        self.displayed_expenses: List[em.Expense] = list(self.expenses)

        self._build_menu_bar()
        self._build_ui()
        self.refresh_table(self.expenses)
        self.refresh_category_dropdown()

    def _build_menu_bar(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Open CSV...", command=self.open_csv)
        file_menu.add_command(label="Save As CSV...", command=self.save_as_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menubar)

    def _build_ui(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tab_expenses = ttk.Frame(self.notebook)
        self.tab_summary = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_expenses, text="1. Expenses & Filters")
        self.notebook.add(self.tab_summary, text="2. Monthly Summary & Chart")

        self._build_expenses_tab()
        self._build_summary_tab()

    # ---------------- TAB 1: EXPENSES & FILTERS ---------------- #
    def _build_expenses_tab(self):
        # --- Add Expense Frame ---
        add_frame = ttk.LabelFrame(self.tab_expenses, text="Add New Expense", padding=10)
        add_frame.pack(fill=tk.X, padx=10, pady=(10, 5))

        ttk.Label(add_frame, text="Date (YYYY-MM-DD):").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.entry_date = ttk.Entry(add_frame, width=15)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.entry_date.grid(row=0, column=1, padx=5)

        ttk.Label(add_frame, text="Category:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.entry_category = ttk.Combobox(
            add_frame,
            width=18,
            values=["Food", "Transport", "Utilities", "Entertainment", "Shopping", "Health", "Other"],
        )
        self.entry_category.grid(row=0, column=3, padx=5)

        ttk.Label(add_frame, text="Amount:").grid(row=0, column=4, sticky=tk.W, padx=5)
        self.entry_amount = ttk.Entry(add_frame, width=12)
        self.entry_amount.grid(row=0, column=5, padx=5)

        ttk.Label(add_frame, text="Description:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=(8, 0))
        self.entry_desc = ttk.Entry(add_frame, width=52)
        self.entry_desc.grid(row=1, column=1, columnspan=4, sticky=tk.W + tk.E, padx=5, pady=(8, 0))

        btn_add = ttk.Button(add_frame, text="Add Expense", command=self.on_add_expense)
        btn_add.grid(row=1, column=5, padx=5, pady=(8, 0), sticky=tk.E)

        # --- Filter Frame ---
        filter_frame = ttk.LabelFrame(self.tab_expenses, text="Filter Expenses", padding=10)
        filter_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(filter_frame, text="Category:").pack(side=tk.LEFT, padx=(0, 5))
        self.filter_cat_var = tk.StringVar(value="All")
        self.filter_cat_combo = ttk.Combobox(
            filter_frame, textvariable=self.filter_cat_var, width=15, state="readonly"
        )
        self.filter_cat_combo.pack(side=tk.LEFT, padx=(0, 15))

        ttk.Label(filter_frame, text="From:").pack(side=tk.LEFT, padx=(0, 5))
        self.filter_start = ttk.Entry(filter_frame, width=12)
        self.filter_start.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Label(filter_frame, text="To:").pack(side=tk.LEFT, padx=(0, 5))
        self.filter_end = ttk.Entry(filter_frame, width=12)
        self.filter_end.pack(side=tk.LEFT, padx=(0, 15))

        ttk.Button(filter_frame, text="Apply Filter", command=self.on_apply_filter).pack(side=tk.LEFT, padx=3)
        ttk.Button(filter_frame, text="Reset", command=self.on_reset_filter).pack(side=tk.LEFT, padx=3)

        # --- Tabulated View (Treeview) ---
        table_frame = ttk.Frame(self.tab_expenses, padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)

        columns = ("date", "category", "description", "amount")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        self.tree.heading("date", text="Date")
        self.tree.heading("category", text="Category")
        self.tree.heading("description", text="Description")
        self.tree.heading("amount", text="Amount")

        self.tree.column("date", width=120, anchor=tk.CENTER)
        self.tree.column("category", width=150, anchor=tk.W)
        self.tree.column("description", width=420, anchor=tk.W)
        self.tree.column("amount", width=120, anchor=tk.E)

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # --- Status / Total Bar ---
        status_frame = ttk.Frame(self.tab_expenses, padding=(10, 0, 10, 10))
        status_frame.pack(fill=tk.X)
        self.lbl_file = ttk.Label(status_frame, text=f"File: {self.current_file}")
        self.lbl_file.pack(side=tk.LEFT)
        self.lbl_total = ttk.Label(status_frame, text="Total: 0.00", font=("Arial", 10, "bold"))
        self.lbl_total.pack(side=tk.RIGHT)

    # ---------------- TAB 2: MONTHLY SUMMARY & CHART ---------------- #
    def _build_summary_tab(self):
        controls = ttk.Frame(self.tab_summary, padding=10)
        controls.pack(fill=tk.X)

        ttk.Label(controls, text="Select Month (YYYY-MM):").pack(side=tk.LEFT, padx=(0, 8))
        self.entry_month = ttk.Entry(controls, width=12)
        self.entry_month.insert(0, datetime.now().strftime("%Y-%m"))
        self.entry_month.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(controls, text="Generate Summary", command=self.on_generate_summary).pack(side=tk.LEFT)

        content = ttk.Frame(self.tab_summary, padding=10)
        content.pack(fill=tk.BOTH, expand=True)

        # Left side: Summary Table
        left_frame = ttk.LabelFrame(content, text="Category Breakdown", padding=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        cols = ("category", "total", "percentage")
        self.summary_tree = ttk.Treeview(left_frame, columns=cols, show="headings", height=12)
        self.summary_tree.heading("category", text="Category")
        self.summary_tree.heading("total", text="Total Spent")
        self.summary_tree.heading("percentage", text="Percentage (%)")

        self.summary_tree.column("category", width=150, anchor=tk.W)
        self.summary_tree.column("total", width=110, anchor=tk.E)
        self.summary_tree.column("percentage", width=110, anchor=tk.E)
        self.summary_tree.pack(fill=tk.BOTH, expand=True)

        self.lbl_monthly_total = ttk.Label(
            left_frame, text="Monthly Total: 0.00", font=("Arial", 11, "bold")
        )
        self.lbl_monthly_total.pack(anchor=tk.E, pady=(10, 0))

        # Right side: Pie Chart Container
        self.chart_frame = ttk.LabelFrame(content, text="Spending Distribution", padding=10)
        self.chart_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.chart_canvas = None

        if not MATPLOTLIB_AVAILABLE:
            ttk.Label(
                self.chart_frame,
                text="Install matplotlib to view pie charts:\npip install matplotlib",
                justify=tk.CENTER,
            ).pack(expand=True)

    # ---------------- ACTIONS ---------------- #
    def refresh_table(self, expenses_to_show: List[em.Expense]):
        for row in self.tree.get_children():
            self.tree.delete(row)

        total = 0.0
        for exp in expenses_to_show:
            self.tree.insert("", tk.END, values=(exp.date, exp.category, exp.description, f"{exp.amount:.2f}"))
            total += exp.amount

        self.displayed_expenses = expenses_to_show
        self.lbl_total.config(text=f"Total ({len(expenses_to_show)} items): {total:.2f}")

    def refresh_category_dropdown(self):
        cats = ["All"] + em.get_unique_categories(self.expenses)
        self.filter_cat_combo["values"] = cats

    def on_add_expense(self):
        try:
            em.add_expense(
                expenses=self.expenses,
                amount_str=self.entry_amount.get(),
                category=self.entry_category.get(),
                description=self.entry_desc.get(),
                date_str=self.entry_date.get(),
                filename=self.current_file,
            )
            self.entry_amount.delete(0, tk.END)
            self.entry_desc.delete(0, tk.END)
            self.refresh_category_dropdown()
            self.refresh_table(self.expenses)
            messagebox.showinfo("Success", "Expense added and saved to CSV.")
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))

    def on_apply_filter(self):
        try:
            filtered = em.filter_by_category(self.expenses, self.filter_cat_var.get())
            filtered = em.filter_by_date_range(
                filtered,
                start_date=self.filter_start.get(),
                end_date=self.filter_end.get(),
            )
            self.refresh_table(filtered)
        except ValueError as e:
            messagebox.showerror("Filter Error", str(e))

    def on_reset_filter(self):
        self.filter_cat_var.set("All")
        self.filter_start.delete(0, tk.END)
        self.filter_end.delete(0, tk.END)
        self.refresh_table(self.expenses)

    def on_generate_summary(self):
        month_str = self.entry_month.get()
        try:
            total, breakdown = em.get_monthly_summary(self.expenses, month_str)
        except ValueError as e:
            messagebox.showerror("Month Error", str(e))
            return

        for row in self.summary_tree.get_children():
            self.summary_tree.delete(row)

        for cat, (cat_total, pct) in breakdown.items():
            self.summary_tree.insert("", tk.END, values=(cat, f"{cat_total:.2f}", f"{pct:.1f}%"))

        self.lbl_monthly_total.config(text=f"Monthly Total ({month_str}): {total:.2f}")

        if MATPLOTLIB_AVAILABLE:
            self._render_pie_chart(breakdown, month_str)

    def _render_pie_chart(self, breakdown, month_str):
        if self.chart_canvas:
            self.chart_canvas.get_tk_widget().destroy()

        if not breakdown:
            return

        labels = list(breakdown.keys())
        sizes = [val[0] for val in breakdown.values()]

        fig, ax = plt.subplots(figsize=(4.2, 3.8), dpi=95)
        ax.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140)
        ax.set_title(f"Spending - {month_str}")
        fig.tight_layout()

        self.chart_canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        self.chart_canvas.draw()
        self.chart_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        plt.close(fig)

    def open_csv(self):
        filepath = filedialog.askopenfilename(
            title="Open Expenses CSV",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")],
        )
        if filepath:
            self.current_file = filepath
            self.expenses = em.load_expenses(self.current_file)
            self.lbl_file.config(text=f"File: {self.current_file}")
            self.refresh_category_dropdown()
            self.refresh_table(self.expenses)

    def save_as_csv(self):
        filepath = filedialog.asksaveasfilename(
            title="Save Expenses As",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
        )
        if filepath:
            em.save_expenses(self.expenses, filepath)
            self.current_file = filepath
            self.lbl_file.config(text=f"File: {self.current_file}")
            messagebox.showinfo("Saved", f"Expenses saved to {filepath}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()