# Läs in hotindikatorer
with open("threatlist.txt", "r") as file:
    threats = file.read().splitlines()

# Läs in nätverksloggen
with open("network.log", "r") as file:
    logs = file.read().splitlines()

print("Hotindikatorer:", threats)
print("Antal loggrader:", len(logs))
