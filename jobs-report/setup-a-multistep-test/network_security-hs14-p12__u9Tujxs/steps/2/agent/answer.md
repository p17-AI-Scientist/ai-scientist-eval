# Circumventing Greylisting – Spammer Strategies  

Greylisting assumes that a spammer’s mail‑transfer agent (MTA) will **not** retry after a temporary (4xx) SMTP error.  A determined adversary can defeat this assumption by altering the sending infrastructure or the SMTP behaviour.  The following techniques are the most common ways a spammer can bypass a greylisting filter.

---

## 1. Implement Full‑SMTP Retry Logic  

### Mechanism  
* The spammer configures its botnet’s MTAs to obey RFC 5321 §4.5.4, i.e., after receiving a 4xx response the client **queues** the message and **retries** after a back‑off interval (typically 5 min → 30 min → 1 h).  
* The retry is performed **with the same envelope triplet** (same IP, MAIL FROM, RCPT TO) so that the greylist entry transitions from “temporary‑reject” to “accept”.  

### Reasoning  
* By mirroring the behaviour of legitimate MTAs, the spammer forces the greylist to treat the source as a normal sender.  
* The added delay (few minutes) is often acceptable for high‑volume spam campaigns that are not time‑sensitive.  

---

## 2. “Pre‑whitelisting” via Known IP Ranges  

### Mechanism  
* Spam operators purchase or lease IP blocks from reputable cloud providers (e.g., AWS, Azure, Google Cloud) that are **already whitelisted** on many target servers because administrators pre‑populate their greylist with those ranges.  
* Alternatively, they **spam‑trap** a target by first sending a legitimate‑looking message from the same IP (or /24) to get the greylist entry created, then immediately follow with spam using the same triplet.  

### Reasoning  
* If the receiving server has a static whitelist (or a long‑lived entry) for the attacker’s IP range, the first SMTP attempt will be accepted without a 4xx delay, nullifying greylisting.  
* This exploits the **whitelisting optimisation** that many administrators enable to avoid delays for trusted senders.  

---

## 3. Manipulating the Triplet Components  

### a) Varying the **MAIL FROM** or **RCPT TO**  
* By rotating the envelope sender address (or using sub‑domains) for each message, each attempt generates a **new triplet** that has never been seen before, causing the greylist to issue a temporary reject for every message.  
* However, the spammer can **pair** this with the retry strategy from (1) so that each individual message eventually passes after the delay.  

### b) Using a **large pool of IPs** (botnet) and **IP‑masking**  
* Some greylist implementations use only the /24 network as the IP component.  
* An attacker can **share the same /24** across many bots, ensuring that the first bot to contact the target creates the greylist entry, and the remaining bots (with different /32 addresses) inherit the whitelist because the entry is stored per /24.  

### Reasoning  
* By aligning the triplet components with the greylist’s granularity, the spammer reduces the number of distinct entries that must be “trained”.  

---

## 4. Exploiting Greylist Expiration Policies  

### Mechanism  
* Greylisting databases often **expire** whitelisted entries after a limited period (e.g., 7 days).  
* The spammer can **maintain a persistent presence** (continuous low‑volume traffic) from the same IP/sender pair to keep the entry alive indefinitely, effectively turning the greylist into a **static allowlist** for that source.  

### Reasoning  
* Continuous benign traffic (e.g., a “heartbeat” email) can be automated at low cost and serves to keep the whitelist fresh, after which high‑volume spam can be sent without encountering a new temporary reject.  

---

## 5. Leveraging Third‑Party Mail Relay Services  

### Mechanism  
* The spammer routes its messages through a **legitimate relay service** (e.g., a compromised corporate mail server or a public SMTP relay) that already has a solid reputation and is likely whitelisted.  
* The final delivery to the target originates from the relay’s IP, bypassing the need to pass greylisting at all.  

### Reasoning  
* Greylisting is applied **before** the message reaches the relay’s own inbound filter; therefore, once the message is accepted by the relay, the target sees it as coming from a trusted source.  

---

## 6. Timing Attacks – Rapid Retries  

### Mechanism  
* Some greylist implementations enforce a **minimum wait time** (e.g., ≥ 5 min) before accepting a retry.  
* An attacker can send the **same message multiple times** in rapid succession from different bots, hoping that one of them hits the greylist **after** the required interval by virtue of network latency or intentional delay in the bot’s code.  

### Reasoning  
* Although less reliable, this probabilistic approach can succeed when the volume of bots is large enough that at least one will satisfy the timing constraint.  

---

## 7. Manipulating SMTP Response Codes  

### Mechanism  
* Instead of adhering to the standard 4xx temporary error, a sophisticated spam bot may **fabricate a 250 OK** on the first attempt, thus **tricking** the greylist engine (if it relies solely on response codes) into treating the transaction as successful.  
* This requires the attacker to control the receiving MTA, which is possible in a **man‑in‑the‑middle** scenario (e.g., when the greylist is implemented as a **proxy** that can be fooled by spoofed responses).  

### Reasoning  
* By bypassing the explicit temporary‑reject signal, the greylist never records the “first‑time” event, and subsequent deliveries are accepted immediately.  

---

## 8. Summary  

A spammer can circumvent greylisting by:

1. **Implementing proper SMTP retry logic**, thus satisfying the core assumption of the defense.  
2. **Using IP ranges that are pre‑whitelisted** or quickly gaining whitelist status via legitimate‑looking traffic.  
3. **Aligning triplet components** with the greylist’s granularity (e.g., shared /24, static envelope).  
4. **Maintaining persistent low‑volume traffic** to keep whitelist entries alive.  
5. **Routing through legitimate relays** that are already trusted.  
6. **Exploiting timing windows** with large botnets.  
7. **Fooling the greylist’s response‑code handling** when possible.  

Each technique reduces or eliminates the delay that greylisting imposes, turning the filter into an ineffective barrier against a determined adversary.
