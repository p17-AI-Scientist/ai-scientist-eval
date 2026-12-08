Eve can forge Alice’s session cookie because the session ID is predictable and contains no secret. It is computed as

```python
SHA1(str(login_time_in_seconds) + "alice.muster@gmail.com").hexdigest()[:16]
```

The password argument is not used at all. Thus, if Eve knows or can guess Alice’s username (the email address) and her approximate login time, she can enumerate a small range of Unix timestamps around that time, compute the corresponding 16-hex-digit hashes, and send the resulting value as her own cookie:

```http
Cookie: sid=d6826fb6b31de8f6
```

If she does not know the exact login time, the search space is tiny: for example, only 3600 candidates for a one-hour window and 86400 for a one-day window. She can try them against the server or wait until Alice logs in and then guess the current timestamp. Once the server receives the correct `sid`, it associates Eve’s request with Alice’s session and treats Eve as Alice. The hash’s apparent 64-bit output does not prevent this, because its only variable input is a low-entropy timestamp; a secret random salt or a CSPRNG-generated session ID would be needed to stop this attack.
