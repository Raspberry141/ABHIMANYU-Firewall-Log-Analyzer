from pyfiglet import figlet_format
from colorama import Fore, Style
import pandas as pd

print(Fore.RED + figlet_format("ABHIMANYU"))
print(Fore.RED + "[*] Created by Vizz\n" + Style.RESET_ALL)

def analyze_firewall_logs(log_file):
    df = pd.read_csv(log_file)
    print(Fore.YELLOW + "[*] Firewall Events Summary" + Style.RESET_ALL)
    print(df["Action"].value_counts())

    blocked_ips = df[df["Action"] == "DROP"]["SourceIP"].unique()
    print(Fore.RED + "[!] Blocked IPs Detected:" + Style.RESET_ALL)
    for ip in blocked_ips:
        print(Fore.MAGENTA + f" -> {ip}" + Style.RESET_ALL)

analyze_firewall_logs("pfirewall.csv")