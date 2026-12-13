# Greylisting – How It Works  

Greylisting is an anti‑spam technique that exploits the **temporary‑failure** response of the Simple Mail Transfer Protocol (SMTP). The basic idea is to **delay** the acceptance of a message from a previously unseen sending source and only deliver it if the sending server re‑tries the delivery after a short interval, as required by the SMTP specification.  

---

## 1. Observation underlying greylisting  

* According to RFC 5321 (SMTP), when a receiving server returns a **4xx** reply code (e.g., `451 Temporary local problem`), the sending server **must** retry delivery later (usually after a back‑off period of a few minutes to several hours).  
* Legitimate MTAs (mail transfer agents) follow this rule.  
* The majority of spam‑sending software either **does not implement** the retry logic correctly or **gives up** after the first failure to save resources.  

---

## 2. The tri‑tuple key  

When an SMTP connection is received, the greylisting system extracts a **triplet** that uniquely identifies the sending source:

| Component | Typical value |
|-----------|----------------|
| **IP address** of the sending host (or /24 network) | `198.51.100.23` |
| **Envelope sender** (MAIL FROM) | `spam@example.com` |
| **Envelope recipient** (RCPT TO) | `user@mydomain.edu` |

The triplet is stored in a small database together with a timestamp.

---

## 3. Decision process  

1. **First encounter** – The triplet is **absent** from the database.  
   * The server returns a **temporary failure** (e.g., `451 4.7.1 Please try again later`).  
   * The message is **temporarily rejected**; the sending MTA must queue it and retry later.  

2. **Subsequent attempt** – The same triplet appears again **after a configurable delay** (commonly 5–15 minutes).  
   * The server now returns a **250 OK** and accepts the message.  
   * The triplet is marked as **whitelisted** for a longer period (days to weeks) so that future messages from the same source are delivered immediately.  

3. **Repeated failures** – If the sending host never retries (or retries after an excessively long interval), the message is never accepted and eventually discarded.  

---

## 4. Why it works against spam  

* **Spam bots** often use a large pool of compromised hosts that send a single message and then disappear. They either lack proper retry logic or abort after the first 4xx response, causing the message to be dropped.  
* **Legitimate MTAs** are required to retry, so genuine mail eventually passes the greylist after the short delay.  

---

## 5. Practical considerations  

* **Whitelisting** – Trusted senders (e.g., major ISPs, corporate MTAs) can be pre‑populated in the database to avoid unnecessary delays.  
* **Granularity** – Some implementations use a **/24 network mask** instead of a single IP to accommodate large sender farms that rotate IPs.  
* **Expiration** – Whitelisted entries expire after a configurable period (e.g., 7 days) to adapt to changes in the sender’s infrastructure.  
* **Potential drawbacks** – Initial delivery delay (typically a few minutes) may be noticeable for time‑critical messages; some poorly implemented MTAs may never retry, causing false‑positives.  

---

## 6. Summary  

Greylisting leverages the mandatory retry behavior defined by SMTP. By temporarily rejecting first‑time deliveries based on a sender‑recipient‑IP triplet, it forces legitimate MTAs to resend after a short interval while discarding many spam attempts that lack proper retry logic. The method is simple, requires only lightweight state, and provides an effective first line of defense against bulk unsolicited email.
