try:
    # Läs in hotindikatorer
    with open("threatlist.txt", "r") as file:
        threats = file.read().splitlines()

    # Läs in nätverksloggen och ignorera tomrader
    with open("network.log", "r") as file:
        logs = []

        for line in file:
            if line.strip():
                logs.append(line.strip())

except FileNotFoundError as error:
    print("Filen saknas:", error.filename)
    raise SystemExit(1)

print("Hotindikatorer:", threats)
print("Antal loggrader:", len(logs))

# Jämför nätverksloggen med hotlistan
hits = 0
matched_logs = []

for log in logs:
    parts = log.split()
    
    if len(parts) != 4:
         print("Loggraden kunde inte analyseras.")
         continue
         
    source_ip = parts[2]
    destination_ip = parts[3]

    if source_ip in threats or destination_ip in threats:
        print("TRÄFF:", log)
        hits += 1
        matched_logs.append(log)
        
print ("Antal träffar:", hits)

# Spara resultatet
with open("results.txt", "w") as file:
    file.write(f"Antal träffar: {hits}\n")

    for log in matched_logs:
        file.write(log + "\n")

print("Resultatet har sparats i results.txt")

