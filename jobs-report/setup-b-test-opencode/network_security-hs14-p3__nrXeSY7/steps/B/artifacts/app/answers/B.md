# Answer B

**Two strategies to increase SSH’s resistance to password‑cracking attacks**

---

1. **Enforce strong, high‑entropy passwords and password‑quality policies**
   * **Reasoning:**  The security of password authentication in SSH is directly tied to the entropy of the credential.  By requiring a minimum length (e.g., ≥ 12 characters), a mix of character classes (uppercase, lowercase, digits, symbols), and prohibiting common dictionary words, the space of possible passwords grows exponentially.  This dramatically raises the number of guesses an attacker must make, turning a feasible offline brute‑force attack into an impractical one.  The increased entropy also mitigates the effectiveness of online guessing because the server will lock out or rate‑limit after a few failed attempts, and the attacker cannot quickly try all combinations.

2. **Deploy rate‑limiting and account lock‑out mechanisms (e.g., `Fail2Ban`, `pam_tally2`, or `sshguard`)**
   * **Reasoning:**  Even if an attacker obtains a list of candidate passwords (through dictionary or credential‑stuffing attacks), limiting the number of authentication attempts per unit time reduces the attack’s throughput.  Tools such as `Fail2Ban` monitor SSH logs and temporarily block an IP after a configurable number of failed logins, while PAM modules like `pam_tally2` can lock the account after a set number of consecutive failures.  By throttling or temporarily disabling login attempts, the attacker’s offline dictionary attacks become too slow to be practical, and any online brute‑force effort is effectively stopped after a few tries.

Both measures address different aspects of the threat model: strong passwords expand the theoretical search space, while rate‑limiting curtails the practical ability of an attacker to probe that space.
