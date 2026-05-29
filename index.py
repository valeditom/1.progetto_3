import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# PARTE 1 -  VARIABILI E TIPI DI DATI

nome = "Valerio Di Tomaso"
età = 31
saldo_conto = 1250.30
vip = True

print(f"Info Cliente: {nome} - {età} - {saldo_conto} - {vip}")
print()

destinazioni = ["Madrid", "Lisbona", "Amsterdam", "Sofia", "Belgrado", "Stoccolma"]
print(destinazioni)
print()

destinazione_prezzo = {"Madrid": 500, "Lisbona": 450,  "Amsterdam": 650, "Sofia": 300, "Belgrado": 320, "Stoccolma": 800}
print(destinazione_prezzo)
print()


# PARTE 2 - OOP

class Cliente:
    def __init__(self, nome, età, vip):
        self.nome = nome
        self.età = età
        self.vip = vip

    def __str__(self):
        if(self.vip):
            return f"Il cliente {self.nome} ({self.età} anni) attualmente è un cliente con status VIP!"
        else:
            return f"Il cliente {self.nome} ({self.età} anni) non è un cliente VIP!"

nuovo_cliente = Cliente("Gianni", 25, True)
secondo_cliente = Cliente("Angelica", 40, False)

class Viaggio:
    def __init__(self, destinazione, prezzo, durata):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.durata = durata
    
    def __str__(self):
        return f"Il viaggio a {self.destinazione} dura {self.durata} giorni al prezzo di {self.prezzo} €!"
    

nuovo_viaggio = Viaggio("Barcellona", 700, 5)
secondo_viaggio = Viaggio("Amsterdam", 1200, 10)

class Prenotazione:
    def __init__(self, cliente, destinazione):
        self.cliente = cliente
        self.destinazione = destinazione

    def calcola_importo(self):
        if self.cliente.vip:
            importo = self.destinazione.prezzo * 0.9
        else:
            importo = self.destinazione.prezzo
        
        return importo

    def dettagli(self):
        print("Dettaglio viaggio:")
        print(self.cliente)
        print(self.destinazione)
        print(f"Totale: { self.calcola_importo() } €")

prima_prenotazione = Prenotazione(nuovo_cliente, nuovo_viaggio)
seconda_prenotazione = Prenotazione(secondo_cliente, secondo_viaggio)

prima_prenotazione.dettagli()
print()
seconda_prenotazione.dettagli()
print()


# PARTE 3 - NUMPY

prezzo_prenotazioni = np.random.randint(200, 2001, 100)
print("Array Prezzi: ", prezzo_prenotazioni)

media_prezzi = np.mean(prezzo_prenotazioni)
print(f"Prezzo medio: { media_prezzi }")

prezzo_min = np.min(prezzo_prenotazioni)
print(f"Prezzo minimo: { prezzo_min }")

prezzo_max = np.max(prezzo_prenotazioni)
print(f"Prezzo minimo: { prezzo_max }")

deviazione_prezzi = np.std(prezzo_prenotazioni)
print(f"Deviazione standard: { deviazione_prezzi }")

sopra_media = prezzo_prenotazioni > media_prezzi
percentuale = (np.sum(sopra_media) / len(prezzo_prenotazioni)) * 100
print(f"Percentuale prenotazioni sopra la media: {percentuale:.2f}%")


# PARTE 4 - PANDAS

dati = {
    "Cliente": [ "Mario Rossi", "Anna Verdi", "Luca Bianchi", "Giulia Neri", "Valerio Di Tomaso", "Luca Bianchi", "Valerio Di Tomaso", "Carlo Verdone", "Luca Bianchi", "Cristian De Sica"],
    "Destinazione": [ "Parigi", "Tokyo", "Parigi", "Londra", "Tokyo", "Parigi", "Buenos Aires", "Pechino", "Buenos Aires", "Tokyo"],
    "Prezzo": [ 1200, 2500, 1100, 900, 2300, 1300, 800, 1500, 2000, 1300 ],
    "Giorno_Partenza": [ "2026-06-10", "2026-07-01", "2026-06-15", "2026-08-20", "2026-07-10", "2026-07-05", "2026-06-05", "2026-09-15", "2026-08-15", "2026-09-05" ],
    "Durata": [ 5, 10, 4, 3, 9, 6, 4, 3, 9, 6 ],
    "Incasso": [ 1200, 2500, 1100, 900, 2300, 1300, 800, 1500, 2000, 1300 ]
}

df = pd.DataFrame(dati)
print(df)
print()

incasso_totale = df["Incasso"].sum()

print(f"Incasso totale: { incasso_totale } €")
print()

incasso_medio = df.groupby("Destinazione")["Incasso"].mean()

print("Incasso medio per destinazione:")
print(incasso_medio)
print()

top_destinazioni = df["Destinazione"].value_counts().head(3)

print("Top 3 destinazioni più vendute:")
print(top_destinazioni)


# PARTE 5 - MATPLOTLIB

# GRAFICO A BARRE

incasso_destinazione = df.groupby("Destinazione")["Incasso"].sum()

plt.figure(figsize=(6,4))

plt.bar(
    incasso_destinazione.index,
    incasso_destinazione.values
)

plt.title("Incasso per destinazione")

plt.xlabel("Destinazione")

plt.ylabel("Incasso (€)")

plt.show()

# GRAFICO A LINEE

incasso_giornaliero = df.groupby("Giorno_Partenza")["Incasso"].sum()

plt.figure(figsize=(8,4))

plt.plot(
    incasso_giornaliero.index,
    incasso_giornaliero.values,
    marker="o"
)

plt.title("Andamento giornaliero incassi")

plt.xlabel("Data")

plt.ylabel("Incasso (€)")

plt.xticks(rotation=45)

plt.show()

# GRAFICO A TORTA

vendite_destinazioni = df["Destinazione"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    vendite_destinazioni.values,
    labels=vendite_destinazioni.index,
    autopct="%1.1f%%"
)

plt.title("Percentuale vendite per destinazione")

plt.show()


# PARTE 6 - ANALISI AVANZATA

categorie = {
    "Parigi": "Europa",
    "Londra": "Europa",
    "Tokyo": "Asia",
    "Pechino": "Asia",
    "Buenos Aires": "America"
}

df["Categoria"] = df["Destinazione"].map(categorie)

incasso_categoria = df.groupby("Categoria")["Incasso"].sum()

print(incasso_categoria)
print()

durata_media = df.groupby("Categoria")["Durata"].mean()

print(durata_media)
print()

df.to_csv("prenotazioni_analizzate.csv", index=False)


# PARTE 7 - ESTENSIONI

def top_clienti(df, n):

    classifica = df["Cliente"].value_counts().head(n)

    return classifica

print(top_clienti(df, 3))
print()

# Dati aggregati
incasso_medio = df.groupby("Categoria")["Incasso"].mean()
print(incasso_medio)
print()

durata_media = df.groupby("Categoria")["Durata"].mean()
print(durata_media)
print()

# Figura
fig, ax = plt.subplots(1,2)
ax[0].bar(incasso_medio.index, incasso_medio.values)
ax[1].plot(durata_media.index, durata_media.values, marker="o")
plt.show()
