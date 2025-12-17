# Vulnerable code
'''
url = input("Enter URL: ")
response = requests.get(url)
print(response.text)
'''

# secure code

import ipaddress
import socket
from urllib.parse import urlparse
import requests

ALLOWED_HOSTS = {"example.com", "api.example.com"}

def is_private_host(hostname: str) -> bool:
    ip = ipaddress.ip_address(socket.gethostbyname(hostname))
    return ip.is_private or ip.is_loopback or ip.is_link_local

def fetch_secure(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ("https",):
        raise ValueError("Only https allowed")

    host = parsed.hostname
    if not host or host not in ALLOWED_HOSTS:
        raise PermissionError("Host not allowed")

    if is_private_host(host):
        raise PermissionError("Private/internal host blocked")

    r = requests.get(url, timeout=5)
    r.raise_for_status()
    return r.text
