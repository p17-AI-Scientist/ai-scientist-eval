```markdown
# Question A: Session State

The session ID is predictable because it is derived only from the login timestamp and the username; the password is not used at all. Alice's username, `alice.muster@gmail.com`, is either known or guessable, and `time.time()` has only one-second resolution. Therefore Eve does not need to steal the cookie from Alice's computer: she can compute it herself.

Let \(U = \texttt{alice.muster@gmail.com}\). If Eve knows or estimates Alice's login time to within a small interval, she tries candidate timestamps \(t\) in that interval and computes

\[
S_t = \operatorname{SHA1}(\texttt{str}(\operatorname{int}(t)) + U).\operatorname{hexdigest}()[:16].
\]

For each candidate \(S_t\), she sends a request to `https://www.bob.example.com` with the cookie

```http
Cookie: sid=S_t
```

If \(S_t\) is Alice's current session ID, the server treats Eve as Alice and grants access to Alice's authenticated session. Since the timestamp has one-second granularity, the search space is tiny: if Eve knows the login time to the second, she tries one value; if she knows only the day, she tries at most \(86400\) values, which is trivial; if she knows the approximate minute, she tries about \(60\) values. Thus Eve can impersonate Alice without knowing Alice's password and without access to Alice's computer, as long as Alice's session is still valid.

A secure implementation would generate the session ID using a cryptographically secure random number generator with sufficient entropy, e.g. `secrets.token_urlsafe(32)`, and would not derive it from public or predictable values such as the username and current time.
```
