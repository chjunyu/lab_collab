import tkinter as tk
from tkinter import messagebox
from clips import Environment

# -----------------------
# Create CLIPS Environment
# -----------------------
env = Environment()

# Define Knowledge Base
env.build("""
(defrule covid-high-risk
   (fever yes)
   (cough yes)
=>
   (assert (diagnosis "High risk of COVID-19. Please get tested immediately.")))
""")

env.build("""
(defrule covid-low-risk
   (fever no)
   (cough yes)
=>
   (assert (diagnosis "Mild symptoms. Observe your condition.")))
""")

env.build("""
(defrule no-covid
   (fever no)
   (cough no)
=>
   (assert (diagnosis "No COVID-19 symptoms detected.")))
""")

# -----------------------
# Tkinter GUI
# -----------------------

def diagnose():
    fever_val = fever_var.get()
    cough_val = cough_var.get()

    if fever_val == "" or cough_val == "":
        messagebox.showwarning("Input Error", "Please answer all questions!")
        return

    # Reset CLIPS
    env.reset()

    # Insert facts
    env.assert_string(f'(fever {fever_val})')
    env.assert_string(f'(cough {cough_val})')

    # Run CLIPS Engine
    env.run()

    # Extract diagnosis
    result = ""
    for fact in env.facts():
        if fact.template.name == "diagnosis":
            result = fact[0]

    messagebox.showinfo("Diagnosis Result", result)

# Tkinter UI Setup
root = tk.Tk()
root.title("COVID-19 Expert System")
root.geometry("400x300")

tk.Label(root, text="COVID-19 Diagnosis", font=("Arial", 16)).pack(pady=10)

fever_var = tk.StringVar()
cough_var = tk.StringVar()

tk.Label(root, text="Do you have fever?").pack()
tk.Radiobutton(root, text="Yes", variable=fever_var, value="yes").pack()
tk.Radiobutton(root, text="No", variable=fever_var, value="no").pack()

tk.Label(root, text="Do you have cough?").pack()
tk.Radiobutton(root, text="Yes", variable=cough_var, value="yes").pack()
tk.Radiobutton(root, text="No", variable=cough_var, value="no").pack()

tk.Button(root, text="Diagnose", command=diagnose).pack(pady=20)

root.mainloop()
