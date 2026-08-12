import subprocess
import re
from datetime import datetime
import psycopg2

# Establishing Postgres connection
connection = psycopg2.connect

target_ip = "1.1.1.1"

# getting timestamp
timestamp = datetime.now()

# performing ping
output = subprocess.run(['ping', '-c', '1', target_ip], capture_output = True, text = True)

# extracting latency from ping output
latency = None

latency_match = re.search(r'time=([\d.]+)', output.stdout)
if latency_match:
	latency = float(latency_match.group(1))


