# docs/graph_energie.py
import matplotlib.pyplot as plt

composants = ["Arduino", "BME680", "Buzzer", "Servo", "Caméra", "LEDs"]
courants = [50, 12, 30, 250, 200, 100]

plt.figure(figsize=(10, 5))
plt.bar(composants, courants, color=["#38bdf8", "#22c55e", "#f59e0b", "#ef4444", "#a855f7", "#eab308"])
plt.title("Consommation par composant (mA)")
plt.ylabel("Courant (mA)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("docs/consommation.png", dpi=150)
print("✅ Graphique généré : docs/consommation.png")