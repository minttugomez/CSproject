LINK: https://github.com/minttugomez/CSproject

Installation instructions at https://github.com/minttugomez/CSproject/blob/main/README.md

FLAW 1:
A01:2021 Broken Access Control: Changing a number in the URL shows someone else's data.

https://github.com/minttugomez/CSproject/blob/142d37217de532b855fd72d16b4661abd97db604/webapp/polls/views.py#L66

description of flaw 1...
how to fix it...

- error page does not show who is logged in so needs to be explained in the essay

FLAW 2:
A02:2021 Cryptographic Failures: Passwords stored with a weak, outdated hash

https://github.com/minttugomez/CSproject/blob/e709e0f0905ba3408e5925dd14612b43bc1e9631/webapp/webapp/settings.py#L104

description of flaw 2...
how to fix it...

- note that to fix the flaw, the insecure passwords need to be updated
- if there is doubt that the passwords may have leaked, users should be informed to not use the same password in other apps either

FLAW 3:
A03:2021 Injection: SQL injection in a poll search

https://github.com/minttugomez/CSproject/blob/72e4a05327350a4c47b87c3ff5d09e994ba77dd3/webapp/polls/views.py#L75

description of flaw 3...
how to fix it...

FLAW 4:
A07:2021 Identification and Authentication Failures: Logout doesn't end the session

https://github.com/minttugomez/CSproject/blob/41b6792d322b1604e252e555f679a60544509008/webapp/polls/views.py#L88

description of flaw 4...
how to fix it...

FLAW 5:
A09:2021 Security Logging and Monitoring Failures: Failed logins aren't logged, so a brute-force attack goes unseen

https://github.com/minttugomez/CSproject/blob/0732909445d209da8f57e1d7fbd0aa7da843f1e0/webapp/polls/views.py#L99

description of flaw 5...
how to fix it...
