import time
import psycopg2
import requests

# Database connection configuration (using local Unix socket for user 'alex')
DB_CONFIG = {
    "dbname": "uptime_monitor",
    "user": "alex",
}

# Browser User-Agent to prevent 403 blocks from Cloudflare/AI firewalls
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def check_hosts():
  conn = psycopg2.connect(**DB_CONFIG)
  cursor = conn.cursor()

  # 1. Fetch all hosts from the database
  cursor.execute("SELECT id, name, url FROM hosts;")
  hosts = cursor.fetchall()

  print(
      f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Checking {len(hosts)} AI hosts..."
  )

  for host_id, name, url in hosts:
    status_code = None
    response_time = 0.0

    start_time = time.time()
    try:
      # Send HTTP request with browser headers and a timeout
      response = requests.get(url, headers=HEADERS, timeout=10)
      response_time = round(time.time() - start_time, 4)
      status_code = response.status_code
    except requests.exceptions.RequestException as e:
      response_time = round(time.time() - start_time, 4)
      status_code = 0  # 0 indicates total connection failure
      print(f"❌ Error checking {name} ({url}): {e}")

    # Determine if status is successful (HTTP codes 200 through 399)
    is_up = 200 <= status_code < 400 if status_code else False

    # 2. Insert the result into the pings table using your actual schema columns
    cursor.execute(
        """
            INSERT INTO pings (host_id, status, latency)
            VALUES (%s, %s, %s);
        """,
        (host_id, is_up, response_time),
    )
    conn.commit()
    print(
        f"✅ Checked: {name} | Up: {is_up} (Code: {status_code}) | Latency: {response_time}s"
    )

  cursor.close()
  conn.close()


if __name__ == "__main__":
  check_hosts()
