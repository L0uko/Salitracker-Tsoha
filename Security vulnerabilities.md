Security vulnerabilities
Im using the OWASP Top ten 2017

Flaw 1:
A9:2017-Using Components with Known Vulnerabilities
By using an outdated version of Werkzeug python library, it is vulnerable to a vulnerability "Werkzeug debugger vulnerable to remote execution when interacting with attacker controlled domain" https://github.com/pallets/werkzeug/security/advisories/GHSA-2g68-c3qc-8985
Exploiting this vulnerability could enable attackers to execute arbitrary code on the server, potentially gaining unauthorized access to sensitive data or further compromising the application.
To fix this vulnerability, keep up to date versions of components. 

FLAW 2:
A3:2017-Sensitive Data Exposure
Not hashing passwords when registering users creates a vulnerability for sensitive data exposure.

From an extenral perpective, if a database containing passwords stored in plaintext would be breached, for example by some other methods like SQL injections, network intrusions or perhaps by hosting service provider's mistake. The attacker would have immediate access to user's passwords in a plaintext format. Allowing attackers immediate access to passwords and credentials.

If plaintext passwords were to have been stolen from database, there would essentially be no time in between for the attack to have happened and the passwords to have been in use. 

With some users reusing passwords between different services such as emails and social media platforms. This issue becomes more magnified in the context of a user, when the attacker can with a single plaintext password gain access to other important services too.

For example with the default hashing by Werkzeug library is by scrypt hashing. This prolongs cracking of individual passwords, even with relatively easy passwords, cracking it would take months to crack a single password.

Appropriate fix would be to hash user passwords with Werkzeug library.
Uncomment the fix in users.py on lines 14 and 34 and comment the replacing line next to it

FLAW 3:
A2:2017-Broken Authentication
Not checking registering users passwords against a list of most commonly used ie. unsafe passwords, it is vulnerable for malicious actors to brute force user's accounts by guessing passwords that are commonly used, like 12345678 or qwerty.

A robust authentication design must take in mind the occasional carelessness of internet users, who use easily guessed passwords or recycle passwords from service to service.

Appropriate fix would be to check registering password against most commonly used passwords. Uncomment to fix:


FLAW 4: 
A6:2017-Security miscofiguration
secret key in versioncontrol

FLAW 5:
A5:2017-Broken Access Control



