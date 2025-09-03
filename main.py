import tkinter as tk
from tkinter import scrolledtext, messagebox
from backend.explain import explain_code_with_ollama

def run_explanation():
    code = code_input.get("1.0", tk.END).strip()
    if not code:
        messagebox.showwarning("Input Required", "Please enter some code to explain.")
        return

    explain_button.config(state="disabled")
    output.delete("1.0", tk.END)
    output.insert(tk.END, "⏳ Generating explanation...")
    app.update()

    explanation = explain_code_with_ollama(code)

    output.delete("1.0", tk.END)
    output.insert(tk.END, explanation)
    explain_button.config(state="normal")

# Set up main window
app = tk.Tk()
app.title("🧠 Code Explainer with Local LLM")
app.geometry("900x600")

# Code Input Label
tk.Label(app, text="Paste Your Code Below:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)

# Code Input Box
code_input = scrolledtext.ScrolledText(app, height=15, font=("Courier", 11))
code_input.pack(fill="both", expand=True, padx=10, pady=5)

# Explain Button
explain_button = tk.Button(app, text="Explain Code", font=("Arial", 12, "bold"), command=run_explanation)
explain_button.pack(pady=10)

# Output Label
tk.Label(app, text="Explanation:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)

# Output Box
output = scrolledtext.ScrolledText(app, height=15, font=("Arial", 11))
output.pack(fill="both", expand=True, padx=10, pady=5)

# Run GUI
app.mainloop()
