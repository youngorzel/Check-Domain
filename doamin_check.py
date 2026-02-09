import requests
import socket

print((r"""
_________ .__                   __     ________                        .__        
\_   ___ \|  |__   ____   ____ |  | __ \______ \   ____   _____ _____  |__| ____  
/    \  \/|  |  \_/ __ \_/ ___\|  |/ /  |    |  \ /  _ \ /     \\__  \ |  |/    \ 
\     \___|   Y  \  ___/\  \___|    <   |    `   (  <_> )  Y Y  \/ __ \|  |   |  \
 \______  /___|  /\___  >\___  >__|_ \ /_______  /\____/|__|_|  (____  /__|___|  /
        \/     \/     \/     \/     \/         \/             \/     \/        \/ """))

url = input("URL: ").strip()
if not url.startswith(('http', 'https')):
    url = 'https://' + url

try:
    response = requests.get(url, timeout=8)
    response.raise_for_status()
    print("Domain is alive!")
    print(f"Status code: {response.status_code}")
except requests.Timeout:
    print("Timeout")
except requests.HTTPError:
    print("Domain is down")
except requests.ConnectionError as e:
    if isinstance(e.__cause__, socket.gaierror):
        print("Domain is down")
except Exception as e:
    print(f"Unexpected error: {type(e).__name__: {e}}")

