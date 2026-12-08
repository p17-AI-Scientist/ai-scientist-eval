Weak authentication relies on a single, reusable credential or factor—typically “something you know,” such as a password—and provides low assurance because it can be guessed, phished, reused, or stolen.  
**Example:** logging in with only a username and password.

Strong authentication requires multiple independent factors, or a cryptographically robust challenge-response mechanism, so that compromising one factor is insufficient. The factors should come from different categories: something you know, something you have, and something you are.  
**Example:** logging in with a password plus a one-time code from a hardware token or authenticator app (or a smart card plus PIN), which resists password guessing and replay better than a password alone.

Thus, the key difference is not merely password length but the level of assurance: weak authentication depends on one reusable secret, while strong authentication combines independent factors or cryptographic proofs to bind the login to the legitimate user.
