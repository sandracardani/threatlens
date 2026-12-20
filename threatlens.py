import subprocess
import sys
import ipaddress


# Färgmarkering i terminalen
RED = "\033[31m" if sys.stdout.isatty() else ""
RESET = "\033[0m" if sys.stdout.isatty() else ""

print("\n--- ThreatLens ---\n")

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
    

# Hämta extern hotinformation
if "--online" in sys.argv:
    try:
        response = subprocess.run(
            ["curl", "-fLsS", "--compressed", "--max-time", "20",
             "https://lists.blocklist.de/lists/ssh.txt"],
            capture_output=True,
            text=True,
            check=True
        )

        external_threats = []

        for line in response.stdout.splitlines():
            try:
                ip = ipaddress.ip_address(line.strip())
                external_threats.append(str(ip))
            except ValueError:
                continue

        threats.extend(external_threats)
        print("Externa hotindikatorer:", len(external_threats))

    except (subprocess.CalledProcessError, OSError):
        print("Extern hotlista kunde inte hämtas.")

print("Totalt antal hotindikatorer:", len(threats))
print("Antal loggrader:", len(logs))
print("\n--- Analys ---")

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
        display_parts = parts.copy()

        if source_ip in threats:
            display_parts[2] = f"{RED}{parts[2]}{RESET}"

        if destination_ip in threats:
            display_parts[3] = f"{RED}{parts[3]}{RESET}"

        print("TRÄFF:", " ".join(display_parts))
        hits += 1
        matched_logs.append(log)
        
print("\n--- Resultat ---")

if hits > 0:
    print(f"Antal träffar: {RED}{hits}{RESET}")
else:
    print("Antal träffar:", hits)


# Spara resultatet
with open("results.txt", "w") as file:
    file.write(f"Antal träffar: {hits}\n")

    for log in matched_logs:
        file.write(log + "\n")

print("Resultatet har sparats i results.txt")

