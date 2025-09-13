from datetime import datetime
import pytz
import tkinter as tk
from tkinter import ttk

def update_clock():
    """Atualiza as horas na interface a cada segundo."""
    for city_tz, country in cities_with_countries.items():
        tz = pytz.timezone(city_tz)
        current_time = datetime.now(tz).strftime('%H:%M:%S')
        # Busca o item na tabela pelo nome da cidade e atualiza o tempo
        for item_id in tree.get_children():
            if tree.item(item_id, "values")[0] == city_tz.split('/')[1].replace('_', ' '):
                tree.item(item_id, values=(tree.item(item_id, "values")[0], country, current_time))
                break
    root.after(1000, update_clock)

# Dados das cidades e países
cities_with_countries = {
    "Asia/Kolkata": "India",
    "Europe/London": "United Kingdom",
    "America/New_York": "United States",
    "Asia/Tokyo": "Japan",
    "America/Sao_Paulo": "Brazil",
    "Australia/Sydney": "Australia",
    "Africa/Cairo": "Egypt",
    "Europe/Paris": "France",
    "America/Mexico_City": "Mexico",
    "Asia/Dubai": "United Arab Emirates",
    "Europe/Berlin": "Germany",
    "Asia/Shanghai": "China",
    "Africa/Johannesburg": "South Africa",
    "America/Toronto": "Canada",
    "Europe/Rome": "Italy",
    "America/Los_Angeles": "United States",
    "Asia/Seoul": "South Korea",
    "Australia/Melbourne": "Australia",
    "Europe/Moscow": "Russia",
    "America/Buenos_Aires": "Argentina",
    "Asia/Singapore": "Singapore",
    "Europe/Madrid": "Spain",
    "America/Lima": "Peru",
    "Africa/Nairobi": "Kenya",
    "Asia/Bangkok": "Thailand",
    "Europe/Helsinki": "Finland",
    "America/Santiago": "Chile",
    "Asia/Riyadh": "Saudi Arabia",
    "America/Bogota": "Colombia",
    "Europe/Prague": "Czech Republic",
    "Pacific/Honolulu": "United States (Hawaii)",
    "Pacific/Auckland": "New Zealand",
    "Pacific/Fiji": "Fiji",
    "Australia/Perth": "Australia",
    "Pacific/Port_Moresby": "Papua New Guinea",
    "Pacific/Noumea": "New Caledonia",
}

# Configuração da janela principal
root = tk.Tk()
root.title("🌎 Relógio Mundial")
root.geometry("700x500")
root.configure(bg="#2c3e50")

# Estilo para os widgets
style = ttk.Style()
style.theme_use("clam")  # Escolhe um tema que pode ser modificado
style.configure("Treeview", background="#34495e", foreground="#ecf0f1", fieldbackground="#34495e", font=("Arial", 12))
style.map("Treeview", background=[("selected", "#1abc9c")])
style.configure("Treeview.Heading", background="#2980b9", foreground="#ecf0f1", font=("Arial", 14, "bold"))
style.configure("TLabel", background="#2c3e50", foreground="#ecf0f1", font=("Arial", 20, "bold"))

# Título da tabela
title_label = ttk.Label(root, text="Relógio Mundial", style="TLabel")
title_label.pack(pady=10)

# Cria a tabela usando Treeview
tree = ttk.Treeview(root, columns=("City", "Country", "Current Time"), show="headings", style="Treeview")
tree.heading("City", text="Cidade", anchor=tk.CENTER)
tree.heading("Country", text="País", anchor=tk.CENTER)
tree.heading("Current Time", text="Hora Atual", anchor=tk.CENTER)

# Configura as larguras das colunas
tree.column("City", width=150, anchor=tk.CENTER)
tree.column("Country", width=150, anchor=tk.CENTER)
tree.column("Current Time", width=150, anchor=tk.CENTER)

# Adiciona os dados à tabela
for city_tz, country in cities_with_countries.items():
    city_name = city_tz.split('/')[1].replace('_', ' ')
    tree.insert("", "end", values=(city_name, country, ""))

tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

# Inicia a atualização do relógio
update_clock()

# Loop principal da interface
root.mainloop()