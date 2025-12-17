a01_broken_access_control.js

OWASP Category: A01 – Broken Access Control
OWASP Link: https://owasp.org/Top10/A01_2021-Broken_Access_Control/

Security flaw:
The endpoint returns a user profile based only on the userId in the URL, allowing attackers to access other users’ data by changing the ID. This is an Insecure Direct Object Reference (IDOR), a common form of broken access control.

Why the fix works:
The fix enforces server-side authorization by allowing access only if the requester owns the profile or has an admin role, preventing unauthorized data exposure.

a02_cryptographic_failures.py

OWASP Category: A01 – Broken Access Control
OWASP Link: https://owasp.org/Top10/A01_2021-Broken_Access_Control/

Security flaw:
The route retrieves account data without verifying that the authenticated user is authorized to view that account. Attackers can enumerate user IDs to access other users’ accounts.

Why the fix works:
The fix adds authentication and ownership checks, ensuring object-level authorization is enforced on the server for every request.

a03_injection.java

OWASP Category: A02 – Cryptographic Failures
OWASP Link: https://owasp.org/Top10/A02_2021-Cryptographic_Failures/

Security flaw:
MD5 is a fast, outdated hashing algorithm that is not suitable for password storage. If hashes are leaked, attackers can crack passwords quickly using modern hardware.

Why the fix works:
The fix uses a slow, salted password hashing algorithm (PBKDF2), significantly increasing the cost of brute-force attacks and protecting stored credentials.

a04_insecure_design.py

OWASP Category: A02 – Cryptographic Failures
OWASP Link: https://owasp.org/Top10/A02_2021-Cryptographic_Failures/

Security flaw:
SHA-1 is not designed for password hashing and lacks salting and adaptive work factors. This makes stolen hashes vulnerable to offline cracking.

Why the fix works:
Using bcrypt provides built-in salting and adjustable cost, making password cracking significantly more difficult.

a05_security_misconfiguration.java

OWASP Category: A03 – Injection
OWASP Link: https://owasp.org/Top10/A03_2021-Injection/

Security flaw:
The SQL query is built using string concatenation with user input, allowing attackers to inject malicious SQL code.

Why the fix works:
Prepared statements treat user input as data instead of executable code, preventing SQL injection attacks.

a6.js

OWASP Category: A03 – Injection
OWASP Link: https://owasp.org/Top10/A03_2021-Injection/

Security flaw:
Unvalidated query parameters are passed directly into a NoSQL query, allowing attackers to manipulate query logic using injected operators.

Why the fix works:
The fix validates input type and format before querying, preventing NoSQL operator injection.

a07_ident_auth_failures.py

OWASP Category: A04 – Insecure Design
OWASP Link: https://owasp.org/Top10/A04_2021-Insecure_Design/

Security flaw:
The password reset flow allows anyone to reset a password using only an email address, with no proof of ownership or expiration controls.

Why the fix works:
The fix introduces a time-limited reset token sent through a trusted channel, ensuring only legitimate users can reset their passwords.

a08_software_data_integrity_failures.html

OWASP Category: A08 – Software and Data Integrity Failures
OWASP Link: https://owasp.org/Top10/A08_2021-Software_and_Data_Integrity_Failures/

SRI Reference: https://owasp.org/www-community/controls/Subresource_Integrity

Security flaw:
The application loads third-party JavaScript from a CDN without verifying its integrity, allowing compromised scripts to execute malicious code.

Why the fix works:
Subresource Integrity (SRI) ensures the browser only executes scripts that match an expected cryptographic hash.

a09_logging_monitoring_failures.py

OWASP Category: A10 – Server-Side Request Forgery (SSRF)
OWASP Link: https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/

Security flaw:
The server fetches user-supplied URLs without validation, allowing attackers to access internal services or sensitive network resources.

Why the fix works:
The fix restricts allowed destinations, blocks private IP ranges, and validates URLs, preventing the server from being abused as a proxy.

a10_ssrf.java

OWASP Category: A07 – Identification and Authentication Failures
OWASP Link: https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/

Security flaw:
Passwords are compared directly, implying plaintext storage and insecure authentication practices. If compromised, credentials are immediately exposed.

Why the fix works:
The fix uses bcrypt password verification, ensuring passwords are stored securely and authentication resists offline attacks.