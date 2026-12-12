# Security Vulnerability Report

LINK: https://github.com/L0uko/Salitracker-Tsoha

Installation instructions: follow
[readme.md](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/readme.md) to initialize
PostgreSQL and start the application. Install the pinned Python dependencies
with `pip install -r requirements.txt`. Reproduce the findings only in a local
development environment.

## FLAW 1:

### A9:2017-Using Components with Known Vulnerabilities

The [requirements.txt line 11](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/requirements.txt#L11)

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

During registration,
[users.py line 18](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/users.py#L18)
assigns the submitted password directly to `hash_value`, and
[line 22](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/users.py#L22)
inserts it into the database. During login, the submitted password is compared
directly with the stored value at
[users.py line 40](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/users.py#L40).
Consequently, a person
who can read a database backup or database table can read account passwords
without cracking or reversing a hash. The current
[schema.sql line 38](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/postgres/schema.sql#L38)
also contains a seeded account with an inline password, putting credential
material in the source tree.

Exposure can occur through a database compromise, an accidental backup leak,
or repository access. Users may reuse passwords across services, extending the
impact beyond this application. Localhost deployment does not protect a
password after it has been stored or committed.

The code already imports Werkzeug's `generate_password_hash` and
`check_password_hash`. The proposed secure calls are present but commented out
at [users.py lines 19 and 39](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/users.py#L19).
Hash passwords before inserting them and verify with `check_password_hash`
during login. Existing plaintext
accounts need a controlled migration or password reset; simply switching the
comparison will prevent their old values from authenticating. Remove the
inline seeded password, rotate it if it has been used, and keep real
credentials out of version control.

## FLAW 3:

### A2:2017-Broken Authentication

The project has a common-password list in
[unsecure_passwords.py](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/unsecure_passwords.py#L1),
and `users.py` imports its
check function. However, the registration check is commented out at
[users.py line 15](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/users.py#L15).
Signup only rejects empty passwords; it
does not reject passwords that are widely used or easy to guess. This makes
accounts more vulnerable to guessing and credential-stuffing attempts,
particularly when a user reuses a password from another service.

This control would not by itself stop every attack. A strong password may
still be guessed after enough attempts, and a common-password list can become
stale. The app also needs protections against repeated login attempts.

Enable the existing check before saving a new account and show a useful
validation message when the password is rejected. Maintain the list or use a
reputable breached-password screening service. Add server-side rate limiting
to login attempts, and monitor repeated failures. Do not log submitted
passwords when adding these controls.

## FLAW 4:

### A6:2017-Security Misconfiguration

The Flask session signing key is hard-coded in
[db.py line 7](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/db.py#L7);
the environment-based alternative is commented out at
[db.py line 5](https://github.com/L0uko/Salitracker-Tsoha/blob/add_gitignore/db.py#L5).
Anyone who can read the repository can learn the
key. Flask uses this secret to sign its client-side session cookie, so a known
key makes it possible to forge session data. This matters because routes such
as `/profile` trust the session's `user_id` when selecting which user's
exercise data to show. The risk depends on the application being reachable
and the attacker being able to submit a forged cookie, but the committed key
removes the intended integrity protection.

Load a strong, unique secret from a deployment secret store or protected
environment variable instead of source code. Fail startup if it is missing,
and rotate the current key because it has been exposed in the repository.
Rotating it invalidates existing sessions, which is preferable to continuing
to trust cookies signed with a known key. Do not replace it with a fixed
default or a value checked into Compose or another configuration file.

## FLAW 5:

### A5:2017-Broken Access Control

By checking admin priveledges from url parameter if link is `/admin?is_admin=true`, this creates a vulnerability for Broken Access Control. As some malicous party could compromise and see all the notes of all users. This is a significant flaw, as it relies on client-controlled input, which can be manipulated by an attacker to bypass access restrictions. Relying on client-side data for access control decisions violates the principle of secure server-side validation.

The security failure lies in trusting the user-side-input for determining user priviledges, which is totally unsecure.

Appropriate fix would be to check if user has priveledges based on data from the database.  
Uncomment the fix: