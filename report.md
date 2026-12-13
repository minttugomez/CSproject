LINK: https://github.com/minttugomez/CSproject

Installation instructions at https://github.com/minttugomez/CSproject/blob/main/README.md

FLAW 1:
A01:2021 Broken Access Control: Changing a number in the URL shows someone else's data.

https://github.com/minttugomez/CSproject/blob/474b5b62aa1d9bb230e2d7958c68c8a00f219bda/webapp/polls/views.py#L72

According to the OWASP Top 10:2021 [1], broken access control is the most seen security vulnerability. Broken access control covers flaws related to users being able to access (or make changes to) something they are not supposed to, usually through editing the URL [1].
In my web application, users can write notes that are only visible to themselves, and the collection of the user’s notes can be found on the notes page. Each note title acts as a link to another page where the full note can be read. The URL of this page is of the form localhost/polls/notes/<id>. Because all notes are pulled from the database instead of just the logged-in user’s notes, by editing the id number the user can access other users’ notes.
The fix for this flaw is simple: the query should be filtered by the current user, so other users’ notes cannot be found. In the screenshot the logged in user is “testaccount” and the note they are trying to access is created by “admin”. It is important that this change in retrieval happens on the server side, specifically on a trusted server [1]. This way the user cannot access it or make changes to it.

FLAW 2:
A02:2021 Cryptographic Failures: Passwords stored with a weak, outdated hash

https://github.com/minttugomez/CSproject/blob/474b5b62aa1d9bb230e2d7958c68c8a00f219bda/webapp/webapp/settings.py#L104

Cryptographic failures are related to the failure to keep personal data safe and secure [2]. This personal data can include, but is not limited to, passwords, credit card numbers and other data that can be linked to one person. This data should be kept safe and secure and passwords hashed to not be directly accessible even by the database admins.
In my web application, I decided to use a weak, outdated hash as an example of the cryptographic failures. I used MD5-hash because it is not recommended to be used anymore and should be upgraded to modern password hashing algorithms such as Argon2id, bcrypt, or PBKDF2, according to OWASP [3].
The fix for this flaw I created is to upgrade to a modern, slow hashing algorithm. During the next login, each password will automatically upgrade to the new hash, but for this to work, logging in with the old hash needs to be allowed for the transition period. There are two methods to deal with people not logging in during the transition period: In method one, the passwords are put to expire and to be deleted for those who stay inactive. In method two, the old hashes are wrapped in a new hash, although layered hashes can be easier to crack than using only a modern hash. [3]

FLAW 3:
A03:2021 Injection: SQL injection in a poll search

https://github.com/minttugomez/CSproject/blob/474b5b62aa1d9bb230e2d7958c68c8a00f219bda/webapp/polls/views.py#L81

SQL injection can happen when user inputs are not properly validated, filtered or sanitized in the backend of the application [4].
In my application I used a dynamic query to test SQL injection. The query was in the form of f"SELECT * FROM polls_question WHERE question_text LIKE '%{query}%' " where inputting search text such as “' UNION SELECT id, username || ':' || password, date_joined FROM auth_user -- “ allows user to access other users’ usernames and passwords.
To fix this vulnerability I used Django ORM that builds a parameterized query. Using a safe API or parameterization are the main SQL injection prevention methods [4]. Input validation on the server side is also good, but not a complete defence. Using dynamic SQL queries is generally considered dangerous and risky [4].

FLAW 4:
A07:2021 Identification and Authentication Failures: Logout doesn't end the session

https://github.com/minttugomez/CSproject/blob/474b5b62aa1d9bb230e2d7958c68c8a00f219bda/webapp/polls/views.py#L93

Identification and authentication failures relate to identification, authentication and session data [5]. These failures include weak passwords, weak password recovery systems and incomplete session token validation, to name a few.
In my web application, the example I created for this security issue category was that logout does not end the session. In this case, logout redirects user to the login page but does not invalidate the session token, so everything looks normal to the user until they try to access another URL again and see they are already logged in. This poses a major threat of session hijacking especially in shared computers.
For the simple version of the flaw that I created, a fix is to make sure the session token is invalidated at logout [5]. Not applicable to this small flaw I created, but generally, adding a timeout to tokens is also very important.

FLAW 5:
A09:2021 Security Logging and Monitoring Failures: Failed logins aren't logged, so a brute-force attack goes unseen

https://github.com/minttugomez/CSproject/blob/474b5b62aa1d9bb230e2d7958c68c8a00f219bda/webapp/polls/views.py#L99

Security logging and monitoring failures come from lack of monitoring and logging but also from unclear logs [6]. Without proper logs, certain cyber security breaches can become unnoticeable or untreatable. In my application, this flaw already existed because I had not created a logging system yet. Thus, if an attacker tried to use brute-force attack to guess someone’s password, it would go unseen.
To fix this flaw I created a logging system that logs every failed login attempt. The log includes a timestamp, username and IP-address. In this application the logs are quite simple and need constant monitoring, but for applications in production a more comprehensive and automated logging would be required. OWASP Top 10:2021 “A09 Security Logging and Monitoring Failures” [6] contains a simple list of what types of things should be considered when preventing such failures. These include ensuring proper formatting in logs, ensuring log data is encoded properly and ensuring audit trail in high-value transactions.

References:
OWASP Top 10:2021 and Cheat Sheet Series
[1] https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/
[2] https://top10.owasp.org/2021/A02_2021-Cryptographic_Failures/
[3] https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
[4] https://top10.owasp.org/2021/A03_2021-Injection/
[5] https://top10.owasp.org/2021/A07_2021-Identification_and_Authentication_Failures/
[6] https://top10.owasp.org/2021/A09_2021-Security_Logging_and_Monitoring_Failures/

LLM usage:
Claude AI has been used to double check the project against the project requirements, to brainstorm ideas, and to look for sources for the project building and the security flaws. Claude has also been used to break down the project into smaller, guided steps to help with my own processing, and to test the app and point out what needs to be fixed. Claude also wrote the SQL injection query for me.
AI has not been used to write any returnable code or text.

Spellchecking:
Microsoft Word has been used for spellchecking.
