# Läs in hotindikatorer
with open("threatlist.txt", "r") as file:
    threats = file.read().splitlines()

# Läs in nätverksloggen
with open("network.log", "r") as file:
    logs = file.read().splitlines()

print("Hotindikatorer:", threats)
print("Antal loggrader:", len(logs))

# Jämför nätverksloggen med hotlistan
hits = 0

for log in logs:
    parts = log.split()
    source_ip = parts[2]
    destination_ip = parts[3]

    if source_ip in threats or destination_ip in threats:
        print("TRÄFF:", log)
        hits += 1
        
print ("Antal träffar:", hits)
