**Answer to Question 3**

Greylisting remains one of the most cost‑effective anti‑spam techniques even though many more sophisticated filters exist today. Two principal reasons explain its continued success:

---

### 1. Reliance on legitimate Mail Transfer Agent (MTA) behavior  

Greylisting exploits a fundamental property of the SMTP protocol: a **genuine MTA** follows the “triplet” rule (source IP, envelope sender, and recipient) and, when it receives a temporary failure (4xx) for the first delivery attempt, it **retries** after a configurable delay (typically 5–30 minutes). This retry behavior is mandated by RFC 5321 §4.2.4 and is implemented by virtually all standards‑compliant MTAs (e.g., Postfix, Exim, Microsoft Exchange).  

Spam‑sending infrastructure, on the other hand, often consists of:

| Characteristic | Why it defeats greylisting |
|----------------|----------------------------|
| **Mass‑mailing bots** that open a single TCP connection per recipient and close it immediately after the 4xx response. | No state is kept, so they never retry the same triplet. |
| **Botnets with limited resources** that avoid extra network traffic to reduce detection risk. | Retrying would increase their bandwidth usage and expose their botnet more clearly. |
| **Simplified spam scripts** that treat a 4xx as a permanent failure. | They interpret the temporary error as a rejection, not as a signal to retry. |

Because greylisting leverages a *protocol‑level* requirement rather than heuristics about content or IP reputation, it forces spammers to **invest in a fully RFC‑compliant MTA** for each sending host. This raises the operational cost dramatically, while legitimate mail servers already satisfy the requirement at no extra expense.

---

### 2. Low false‑positive rate and self‑learning nature  

Greylisting’s decision is binary: *accept after successful retry* or *continue to defer*. Consequently:

1. **Near‑zero false positives** – legitimate messages are eventually delivered once the sender’s MTA retries. Users rarely lose important mail, which keeps administrators from disabling the filter.
2. **Automatic whitelisting** – after a successful retry, the (IP, sender, recipient) tuple is cached (often for days or weeks). Subsequent mail from the same tuple bypasses the delay, eliminating any noticeable latency for regular correspondents.

This “learning” effect means that the system’s **per‑sender overhead diminishes over time**, while the **initial barrier remains** for any new or transient sender. Spammers typically rely on a high turnover of IP addresses and sender addresses; each new tuple re‑encounters the delay, causing a cumulative slowdown that hampers large‑scale campaigns.  

Furthermore, the simplicity of the mechanism makes it **resistant to evasion through content manipulation** (unlike Bayesian or reputation‑based filters that can be fooled by word‑sprinkling or IP‑reputation hopping). Attackers would need to rebuild an entire mail‑delivery infrastructure that mimics normal retry patterns for *every* new tuple, a strategy that is economically unattractive.

---

## Conclusion  

Greylisting’s effectiveness endures because it **leverages a universally‑implemented SMTP requirement** that spammers are reluctant to emulate, and because its **binary, self‑learning design yields almost no legitimate‑mail disruption** while imposing repeated delays on new, low‑reputation senders. Together, these factors maintain a high signal‑to‑noise ratio for inbound mail without incurring the computational cost of more complex content‑analysis systems.
