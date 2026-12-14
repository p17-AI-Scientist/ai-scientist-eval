# Answer B – Strategies to Harden SSH Against Password‑Cracking Attacks

When an attacker attempts to guess or brute‑force SSH passwords, the server can be configured to make such attempts more difficult and less rewarding.  Two effective, widely‑deployed hardening measures are:

---

## 1. Enforce **Strong Password Policies** and **Rate‑Limiting**

* **Description** – Require passwords that meet high‑entropy criteria (minimum length, mixed character classes, no dictionary words).  Additionally, configure the SSH daemon (or a supporting PAM module such as `pam_tally2`/`pam_faillock`) to limit the number of consecutive failed login attempts per user or per source IP.

* **Why it helps** – Strong passwords increase the search space, making brute‑force attempts computationally infeasible.  Rate‑limiting slows down repeated guesses, turning an online brute‑force attack from a rapid, automated process into a time‑consuming one that is easily detectable in logs.  After a configurable number of failures, the account can be temporarily locked, further inhibiting automated cracking.

* **Implementation hints** –
  ```
  # /etc/ssh/sshd_config
  PasswordAuthentication yes
  # Use PAM for login throttling
  UsePAM yes
  ```
  Then in `/etc/pam.d/sshd` add:
  ```
  auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900
  auth sufficient pam_unix.so nullok try_first_pass
  auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900
  ```
  This locks an account for 15 minutes after five failed attempts.

---

## 2. **Disable Password Authentication** and **Prefer Public‑Key Authentication**

* **Description** – Turn off `PasswordAuthentication` in the SSH daemon configuration and require clients to authenticate using asymmetric key pairs (e.g., RSA, Ed25519) stored in `~/.ssh/authorized_keys`.  Optionally, enforce `AuthenticationMethods publickey` and disable `ChallengeResponseAuthentication`.

* **Why it helps** – Password‑based login is the only vector that can be attacked with password‑cracking techniques (online dictionary attacks, credential stuffing).  By eliminating password authentication, an attacker cannot apply password‑cracking methods at all; they would need to obtain the private key, which is protected by a passphrase and can be further secured by hardware tokens (e.g., YubiKey) or smart‑card mechanisms.

* **Implementation hints** –
  ```
  # /etc/ssh/sshd_config
  PasswordAuthentication no
  PubkeyAuthentication yes
  AuthenticationMethods publickey
  ```
  After reloading the daemon (`systemctl reload sshd`), only users with a valid authorized public key can log in.

---

### Summary

1. **Strong passwords + rate‑limiting** raise the computational cost and throttle repeated guesses.
2. **Switch to public‑key only authentication** removes the password‑cracking attack surface entirely.

Both measures can be combined for a defence‑in‑depth posture: enforce strong passwords for fallback local accounts while refusing password login for remote SSH access.
