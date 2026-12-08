import tkinter as tk
from tkinter import ttk, messagebox
from analyzer_core import (
    calculate_frequencies,
    suggest_mapping,
    apply_mapping,
)

SAMPLE_CIPHERTEXT = (
    "WKH TXLFN EURZQ IRA MXPSV RYHU WKH ODCB GRJ. "
    "IUHTXHQFB DQDOBVLV LV D FODVVLFDO FUBSWDQDOBVLV WHFKQLTXH XVHG WR EUHDN "
    "VXEVWLWXWLRQ FLSKHUV EB VWXGBLQJ OHWWHU GLVWULEXWLRQV LQ FLSKHUWHAW."
)


class FrequencyAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Substitution Cipher Frequency Analyzer")
        self.root.geometry("860x660")
        self.current_mapping = {}

        # 1. Top Section: Ciphertext Input
        tk.Label(
            root,
            text="Ciphertext Input:",
            font=("Arial", 10, "bold"),
        ).pack(anchor="w", padx=12, pady=(10, 0))

        self.input_text = tk.Text(root, height=6, width=100, font=("Consolas", 10))
        self.input_text.pack(padx=12, pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(
            btn_frame,
            text="Analyze Frequencies",
            command=self.run_analysis,
            bg="#2563eb",
            fg="white",
            font=("Arial", 9, "bold"),
            width=20,
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Load Sample Ciphertext",
            command=self.load_sample,
            width=20,
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Clear All",
            command=self.clear_all,
            width=12,
        ).pack(side="left", padx=5)

        # 2. Middle Section: Frequency Table + Scrollbar + Manual Key Adjustment
        mid_frame = tk.Frame(root)
        mid_frame.pack(fill="both", expand=True, padx=12, pady=6)

        table_frame = tk.Frame(mid_frame)
        table_frame.pack(side="left", fill="both", expand=True)

        columns = ("cipher", "count", "percent", "mapped")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=11)
        self.tree.heading("cipher", text="Cipher Letter")
        self.tree.heading("count", text="Count")
        self.tree.heading("percent", text="Frequency (%)")
        self.tree.heading("mapped", text="Mapped Plain Letter")

        for col in columns:
            self.tree.column(col, width=120, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Manual Key Adjustment Panel
        ctrl_frame = tk.LabelFrame(
            mid_frame,
            text="Manual Key Adjustment",
            padx=12,
            pady=12,
            font=("Arial", 9, "bold"),
        )
        ctrl_frame.pack(side="right", fill="y", padx=(12, 0))

        tk.Label(ctrl_frame, text="Cipher Letter (A-Z):").pack(anchor="w")
        self.cipher_entry = tk.Entry(ctrl_frame, width=14, font=("Consolas", 10))
        self.cipher_entry.pack(pady=3)

        tk.Label(ctrl_frame, text="Plain Letter (A-Z):").pack(anchor="w", pady=(8, 0))
        self.plain_entry = tk.Entry(ctrl_frame, width=14, font=("Consolas", 10))
        self.plain_entry.pack(pady=3)

        tk.Button(
            ctrl_frame,
            text="Update Mapping",
            command=self.update_mapping,
            bg="#16a34a",
            fg="white",
            font=("Arial", 9, "bold"),
            width=16,
        ).pack(pady=(12, 5))

        tk.Button(
            ctrl_frame,
            text="Reset Mapping",
            command=self.run_analysis,
            width=16,
        ).pack(pady=4)

        # 3. Bottom Section: Decrypted Text Preview
        tk.Label(
            root,
            text="Decrypted Text Preview:",
            font=("Arial", 10, "bold"),
        ).pack(anchor="w", padx=12)

        self.output_text = tk.Text(
            root,
            height=6,
            width=100,
            state="disabled",
            bg="#f3f4f6",
            font=("Consolas", 10),
        )
        self.output_text.pack(padx=12, pady=(5, 6))

        # Status Bar
        self.status_var = tk.StringVar(value="Status: Ready. Enter ciphertext or load sample text.")
        tk.Label(
            root,
            textvariable=self.status_var,
            anchor="w",
            fg="#374151",
            font=("Arial", 9),
        ).pack(fill="x", padx=12, pady=(0, 8))

    def load_sample(self):
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", SAMPLE_CIPHERTEXT)
        self.status_var.set("Status: Sample ciphertext loaded. Click 'Analyze Frequencies'.")

    def clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.tree.delete(*self.tree.get_children())
        self.current_mapping = {}
        self._set_output("")
        self.status_var.set("Status: Cleared.")

    def run_analysis(self):
        text = self.input_text.get("1.0", tk.END).strip()
        try:
            freqs = calculate_frequencies(text)
        except ValueError as err:
            messagebox.showerror("Input Validation Error", str(err))
            self.status_var.set("Status: Input validation failed.")
            return

        self.current_mapping = suggest_mapping(freqs)
        self.refresh_table_and_preview(text, freqs)
        total_letters = sum(item[1] for item in freqs)
        self.status_var.set(
            f"Status: Analyzed {total_letters} English letters ({len(freqs)} unique cipher letters)."
        )

    def update_mapping(self):
        c_let = self.cipher_entry.get().strip().upper()
        p_let = self.plain_entry.get().strip().upper()

        if (
            len(c_let) != 1
            or len(p_let) != 1
            or not (c_let.isascii() and c_let.isalpha())
            or not (p_let.isascii() and p_let.isalpha())
        ):
            messagebox.showerror(
                "Invalid Key Mapping",
                "Please enter a single English letter (A-Z) in both fields.",
            )
            return

        if not self.current_mapping:
            messagebox.showwarning(
                "No Analysis Data",
                "Please click 'Analyze Frequencies' before updating the key mapping.",
            )
            return

        text = self.input_text.get("1.0", tk.END).strip()
        try:
            freqs = calculate_frequencies(text)
        except ValueError as err:
            messagebox.showerror("Input Validation Error", str(err))
            return

        self.current_mapping[c_let] = p_let
        self.refresh_table_and_preview(text, freqs)
        self.cipher_entry.delete(0, tk.END)
        self.plain_entry.delete(0, tk.END)
        self.status_var.set(f"Status: Updated key mapping ({c_let} -> {p_let}).")

    def refresh_table_and_preview(self, text, freqs):
        self.tree.delete(*self.tree.get_children())
        for letter, count, pct in freqs:
            mapped = self.current_mapping.get(letter, "-")
            self.tree.insert("", tk.END, values=(letter, count, f"{pct}%", mapped))

        decrypted = apply_mapping(text, self.current_mapping)
        self._set_output(decrypted)

    def _set_output(self, content):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", content)
        self.output_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = FrequencyAnalyzerApp(root)
    root.mainloop()