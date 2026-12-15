**Answer to Question 2 – How a spammer could circumvent greylisting**

Greylisting works by temporarily rejecting the first delivery attempt for a previously unseen *triplet*  
`(IP address of the SMTP client, envelope‑sender address, envelope‑recipient address)`.  
Legitimate MTAs retry the delivery after a delay (usually a few minutes), at which point the
recipient’s server accepts the message.  Spam software that does not retry is discarded.

A spammer can defeat this mechanism in several ways.  The most effective techniques are listed
and analysed below.

---

### 1. Use a large, rotating pool of IP addresses (bot‑net or cloud service)

| Reasoning | How it defeats greylisting |
|-----------|---------------------------|
| Greylisting caches the *IP* component of the triplet.  If every message is sent from a different IP, the recipient server sees a *new* triplet each time. | The server will issue a temporary failure for each new IP, but because the spammer controls the bot‑net he can instantly retry from the *same* IP after the required delay.  By pre‑synchronising the bots (e.g., instructing each bot to wait the greylist timeout before retransmitting), the spammer ensures that the second attempt arrives after the greylist entry has been created, and the message is accepted. |
| Bot‑nets typically contain thousands of compromised hosts that can be instructed to behave like a “well‑behaved” MTA. | The spammer can therefore mimic the retry behaviour of a legitimate server, rendering greylisting ineffective. |

*Rigorous justification*: Greylisting only blocks hosts that *do not* retry.  If the attacker can guarantee a retry from the *same* IP after the server’s timeout, the fundamental assumption of greylisting (spam software is “fire‑and‑forget”) is violated.

---

### 2. Implement proper retry logic in the spam software

| Reasoning | How it defeats greylisting |
|-----------|---------------------------|
| Modern spam‑sending tools (e.g., *SpamAssassin* with the `--retry` flag, specialized mass‑mailers) can be configured to obey the SMTP *4xx* response codes and retry after a configurable back‑off. | The first attempt receives a 4xx (e.g., `451 Temporary failure`).  The spammer’s software waits the required interval (often 5‑15 min) and resends the same triplet, at which point the greylist entry has aged out of the “new” state and the mail is accepted. |
| The retry interval can be hard‑coded to the typical greylist timeout used by the target domain. | The spammer effectively *passes* the greylist test, because the server sees a legitimate retry pattern. |

*Rigorous justification*: Greylisting does not differentiate between a retry performed by a legitimate MTA and one performed by a malicious client; it only checks the timing.  By reproducing the expected timing, the spammer satisfies the check.

---

### 3. Pre‑populate the greylist (“training” the cache)

| Reasoning | How it defeats greylisting |
|-----------|---------------------------|
| Greylisting stores the triplet for a configurable *whitelist* period (often several days). | The attacker first sends a *harmless* message (or even an empty RCPT command) from the chosen IP‑sender‑recipient combination, causing the server to create a greylist entry.  After the server’s delay has elapsed, the attacker immediately follows up with the actual spam payload using the same triplet. |
| The initial “probe” mail may be inconspicuous (e.g., a tiny test message). | Because the entry already exists, the subsequent spam is delivered without further delay. |

*Rigorous justification*: Greylisting’s strength lies in forcing a *delay* on first contact.  By deliberately creating that first contact ahead of the spam campaign, the attacker removes the delay for the real spam, nullifying the protection.

---

### 4. Exploit whitelisting or authentication mechanisms

| Reasoning | How it defeats greylisting |
|-----------|---------------------------|
| Many implementations exempt authenticated clients, trusted IP ranges, or domains that have been manually whitelisted. | A spammer that gains access to a compromised legitimate account (e.g., via credential theft) can send mail through an authenticated session, bypassing greylisting entirely. |
| Similarly, use of a compromised legitimate mail relay (open relay or mis‑configured server) allows the attacker to send from an IP that is already trusted. | The mail is accepted on the first attempt because the server does not apply greylisting to whitelisted/ authenticated sources. |

*Rigorous justification*: Greylisting is deliberately *not* applied to traffic that is presumed trustworthy.  If the attacker can masquerade as such traffic, the protective check is never invoked.

---

### 5. Use “backscatter” techniques that do not require a normal SMTP dialogue

| Reasoning | How it defeats greylisting |
|-----------|---------------------------|
| Some spam campaigns generate forged “bounce” messages by directly injecting mail into the recipient’s queue (e.g., via compromised web forms or open mail relays) without a preceding SMTP transaction. | Since there is no initial RCPT TO handshake, there is no opportunity for the server to issue the temporary 4xx reply that triggers greylisting. |
| The message is simply placed into the mailbox by the attacker’s own compromised infrastructure. | Greylisting, which relies on the SMTP dialogue, cannot intervene. |

*Rigorous justification*: Greylisting protects only the inbound SMTP transaction.  If the attacker bypasses that transaction altogether, the mechanism offers no defence.

---

## Summary

A spammer can circumvent greylisting by **(1) rotating or controlling the sending IP so that legitimate‑looking retries occur**, **(2) employing spam software that respects 4xx responses and retries after the greylist timeout**, **(3) pre‑populating the greylist with a harmless probe**, **(4) abusing authentication/whitelisting to avoid the check**, or **(5) sidestepping the SMTP dialogue altogether**.  Each of these strategies directly attacks the fundamental assumption of greylisting—that spam sources never retry after a temporary failure—thereby rendering the technique ineffective against a determined adversary.
