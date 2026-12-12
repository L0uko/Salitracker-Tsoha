# Security Vulnerability 

LINK: https://github.com/L0uko/Salitracker-Tsoha

Installation instructions: follow
[readme.md](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/readme.md) to initialize
PostgreSQL and start the application by first running `source/bin/activate` and then install the dependencies with `python -m pip install -r requirements.txt`. Then just run `flask run`

## FLAW 1:

### A9:2017-Using Components with Known Vulnerabilities

https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/requirements.txt#L11

By using an outdated version of Werkzeug python library, it is vulnerable to a vulnerability "Werkzeug debugger vulnerable to remote execution when interacting with attacker controlled domain"
https://github.com/pallets/werkzeug/security/advisories/GHSA-2g68-c3qc-8985

Exploiting this vulnerability could enable attackers to execute arbitrary code on the server, potentially gaining unauthorized access to sensitive data or further compromising the application.

Appropriate fix would be to update this dependency in `requirements.txt` file, which instructs  to get an appropriate version of the dependency. Keeping dependencies up-to-date should be a routine part of the development cycle to mitigate risks stemming from vulnerable components. Regular security scans and audits of software dependencies can help to identify outdated or vulnerable dependencies, one of these is for example dependabot which is built in Github. One of the neat things about enabling dependabot is that it can create automatic pull requests to update the dependencies, requiring only accepting the pull request on the project.

To update this: change the Werkzeug version in `requirements.txt` https://github.com/L0uko/Salitracker-Tsoha/blob/requirements.txt#L11 to

```
werkzeug = "^3.1.0"
```
Then run inside the venv `python -m pip install -r requirements.txt`

## FLAW 2:

### A3:2017-Sensitive Data Exposure
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L18
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L40

Not hashing passwords when registering users creates a vulnerability for sensitive data exposure.

From an external perpective, if a database containing passwords stored in plaintext would be breached, for example by some other methods like SQL injections, network intrusions or perhaps by hosting service provider's mistake. The attacker would have immediate access to user's passwords in a plaintext format. Allowing attackers immediate access to passwords and credentials.

And the risk exists also from within organizations. Database administrators, software developers, and other internal empyloyees having access to database. Could potentially view, copy or misuse the passwords in a plaintext form, instead of seeing hashed values.

If plaintext passwords were to have been stolen from database, there would essentially be no time in between for the attack to have happened and the passwords to have been in use my threat actors. As the attackers have no need to decrypt them.

With some users reusing passwords between different services such as emails and social media platforms. This issue becomes more magnified in the context of a user, when the attacker can with a single plaintext password gain access to other important services too.

For example with the default hashing by Werkzeug library is by scrypt hashing. This prolongs cracking of individual passwords, even with relatively easy passwords, cracking it would take months to crack a single password.

Appropriate fix would be to hash user passwords with Werkzeug library.
Uncomment the linked line and comment the one below it to fix: 
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L39
Also uncomment this line and comment the one above it:
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L19

## FLAW 3:

### A2:2017-Broken Authentication
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L15
Not checking registering users passwords against a list of most commonly used ie. unsafe passwords, it is vulnerable for malicious actors to brute force user's accounts by guessing passwords that are commonly used, like qwerty or 12345678.

A robust authentication design must take in mind the occasional carelessness of internet users, who use easily guessed passwords or recycle passwords from service to service.

Appropriate fix would be to check registering password against most commonly used passwords.
Uncomment this line and one below to fix:
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/users.py#L15

## FLAW 4:

### A6:2017-Security Misconfiguration
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/db.py#L7

Putting the secret key in a version-controlled file is a serious security misconfiguration, especially for a production project. Anyone with access to the repository can obtain it. Flask uses this key to sign session cookies so it can detect tampering; the cookie is signed, not encrypted. If an attacker knows the key, they can create modified session data with a signature Flask accepts.

In this context, session data includes a user_id, and the profile route uses that value to retrieve information related to the profile. If the app is reachable and an attacker can identify another valid user ID, a forged session could potentially expose that user’s profile. The key alone does not grant direct database or operating-system access.

To fix this, comment this line and uncomment line 5 
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/db.py#L7


## FLAW 5:

### A5:2017-Broken Access Control
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/routes.py#L80

By checking admin priveledges from url parameter if link is `/admin?is_admin=true`, this creates a vulnerability for Broken Access Control. As some malicous party could compromise and become an admin. Allthough in this contex the admin doesn't do that much but it is beyond the scope of this course.
This is a significant flaw, as it relies on client-controlled input, which can be manipulated by an attacker to bypass access restrictions. Relying on client-side data for access control decisions violates the principle of secure server-side validation.

The security failure lies in trusting the user-side-input for determining user priviledges, which is totally unsecure.

To fix this, uncomment this line and comment the one above it:
https://github.com/L0uko/Salitracker-Tsoha/blob/c22b704fec103eb4fb6dff3d935692c9c92665d9/routes.py#L80
