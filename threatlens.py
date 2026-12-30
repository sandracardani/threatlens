# ===== IMPORT AV MODULER =====
import subprocess  # nosec B404 - Granskad användning av curl
import sys
import ipaddress
import shutil
import argparse
import platform
import os
from datetime import datetime

# ===== FLAGGOR =====

parser = argparse.ArgumentParser(
    description="ThreatLens - analys av nätverksloggar.",
    allow_abbrev=False
)

parser.add_argument(
    "--online",
    action="store_true",
    help="Hämta extern SSH-hotlista från blocklist.de."
)

parser.add_argument(
    "--archive",
    action="store_true",
    help="Spara även resultatet i archive/."
)

parser.add_argument(
    "--version",
    action="version",
    version="ThreatLens 0.1.0"
)

args = parser.parse_args()

# ===== TERMINALINSTÄLLNINGAR OCH FÄRGER =====

RED = "\033[31m" if sys.stdout.isatty() else ""
RESET = "\033[0m" if sys.stdout.isatty() else ""

print("\n--- ThreatLens ---\n")

# ===== MILJÖKONTROLL =====

operating_system = platform.system()

print("Operativsystem:", operating_system)
print("Pythonversion:", platform.python_version())

if operating_system not in ("Linux", "Windows", "Darwin"):
    print("Fel: operativsystemet stöds inte.", file=sys.stderr)
    raise SystemExit(1)

if sys.version_info < (3, 7):
    print("Fel: Python 3.7 eller senare krävs.", file=sys.stderr)
    raise SystemExit(1)

# ===== INLÄSNING AV LOKALA FILER =====

try:
    # Läs in hotindikatorer
    with open("threatlist.txt", "r") as file:
        threats = []

        for line in file:
            if not line.strip():
                continue

            try:
                ip = ipaddress.ip_address(line.strip())
                threats.append(str(ip))
            except ValueError:
                print("Hotlistan innehåller en ogiltig IP-adress.")

    # Läs in nätverksloggen och ignorera tomrader
    with open("network.log", "r") as file:
        logs = []

        for line in file:
            if line.strip():
                logs.append(line.strip())

except FileNotFoundError as error:
    print("Filen saknas:", error.filename, file=sys.stderr)
    raise SystemExit(1)

except (OSError, UnicodeError) as error:
    print(f"Fel vid inläsning: {error}", file=sys.stderr)
    raise SystemExit(1)
    

# ===== EXTERN HOTINFORMATION =====

curl_path = shutil.which("curl")

if args.online and curl_path is None:
    print("Varning: curl saknas. Fortsätter med lokal hotinformation.", file=sys.stderr)

elif args.online:
    try:
        response = subprocess.run(  # nosec B603 - Fasta argument, ingen användarindata
            [curl_path, "-fLsS", "--compressed", "--max-time", "20",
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

# ===== KONTROLL AV HOTLISTAN =====

# Utan hotindikatorer finns inget att jämföra med. Avbryt därför,
# så att "0 träffar" inte misstolkas som att trafiken är säker.
if not threats:
    print("Fel: hotlistan är tom, analysen avbryts.", file=sys.stderr)
    raise SystemExit(1)

# ===== SAMMANSTÄLLNING AV INDATA =====

print("Totalt antal hotindikatorer:", len(threats))
print("Inlästa loggrader:", len(logs))
print("\n--- Analys ---")


# ===== ANALYS OCH VALIDERING =====

# Skapa räknare och resultatlista
hits = 0
analyzed_logs = 0
invalid_logs = 0
matched_logs = []

for log in logs:
    parts = log.split()
    # Kontrollera loggradens struktur    
    if len(parts) != 4:
         print("Loggraden kunde inte analyseras.")
         invalid_logs += 1
         continue
    # Validera käll- och destinationsadress         
    try:
        source_ip = str(ipaddress.ip_address(parts[2]))
        destination_ip = str(ipaddress.ip_address(parts[3]))
    except ValueError:
        print("Loggraden innehåller en ogiltig IP-adress.")
        invalid_logs += 1
        continue
        
    analyzed_logs += 1
    # Identifiera och färgmarkera matchande IP-adresser
    if source_ip in threats or destination_ip in threats:
        display_parts = parts.copy()

        if source_ip in threats:
            display_parts[2] = f"{RED}{parts[2]}{RESET}"

        if destination_ip in threats:
            display_parts[3] = f"{RED}{parts[3]}{RESET}"

        print("TRÄFF:", " ".join(display_parts))
        hits += 1
        matched_logs.append(log)
        
# ===== RESULTATSAMMANSTÄLLNING =====

print("\n--- Resultat ---")
print("Analyserade loggrader:", analyzed_logs)
print("Ogiltiga loggrader:", invalid_logs)

if hits > 0:
    print(f"Antal träffar: {RED}{hits}{RESET}")
else:
    print("Antal träffar:", hits)


# ===== EXPORT AV ANALYSRESULTAT =====

try:
    with open("results.txt", "w") as file:
        file.write(f"Inlästa loggrader: {len(logs)}\n")
        file.write(f"Analyserade loggrader: {analyzed_logs}\n")
        file.write(f"Ogiltiga loggrader: {invalid_logs}\n")
        file.write(f"Antal träffar: {hits}\n\n")

        for log in matched_logs:
            file.write(log + "\n")
except OSError as error:
    print(f"Fel: kunde inte spara results.txt: {error}", file=sys.stderr)
    raise SystemExit(1)

print("Resultatet har sparats i results.txt")

if args.archive:
    try:
        os.makedirs("archive", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        suffix = 0

        with open("results.txt", "rb") as source:
            while True:
                filename = f"archive/results_{timestamp}"
                if suffix:
                    filename += f"_{suffix}"
                filename += ".txt"

                try:
                    destination = open(filename, "xb")
                except FileExistsError:
                    suffix += 1
                    continue

                with destination:
                    shutil.copyfileobj(source, destination)
                break
    except OSError as error:
        print(f"Fel: kunde inte arkivera resultatet: {error}", file=sys.stderr)
        raise SystemExit(1)

    print(f"Resultatet har även sparats i {filename}")

