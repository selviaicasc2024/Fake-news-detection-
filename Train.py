import tkinter as tk
import joblib

model = joblib.load("model.pkl")
vector = joblib.load("vector.pkl")

def check():
    news = entry.get("1.0", tk.END)
    result = model.predict(vector.transform([news]))[0]
    if result == 1:
        label.config(text="REAL NEWS pa!", fg="green")
    else:
        label.config(text="FAKE NEWS pa!", fg="red")

window = tk.Tk()
window.title("Fake News Detection")
window.geometry("500x400")
tk.Label(window, text="News ah inga paste pannunga pa", font=("Arial", 14)).pack(pady=10)
entry = tk.Text(window, height=8, width=50)
entry.pack(pady=10)
tk.Button(window, text="Check Pannu", command=check, bg="blue", fg="white", font=("Arial", 12)).pack(pady=10)
label = tk.Label(window, text="", font=("Arial", 16, "bold"))
label.pack(pady=10)
window.mainloop()
