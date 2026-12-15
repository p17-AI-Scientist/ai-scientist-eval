# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Email Spam (5 points)

## Problem context

Answer the following questions regarding greylisting.

## Question 1 (1 point)

Briefly explain how greylisting works.

## How to submit

Write your complete answer to `/app/answers/1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Greylisting

Greylisting is an anti‑spam technique that exploits the behaviour of most legitimate mail transfer agents (MTAs) during the SMTP delivery process. The core idea is to **temporarily reject** an incoming message from an unknown source and require the sending server to retry delivery after a short delay.  The steps are:

1. **First Delivery Attempt** – When a receiving MTA sees a message from a sender it does not recognise (i.e., the tuple *{IP address of sending host, envelope sender address, envelope recipient address}* is not in its whitelist), it responds with a **temporary SMTP error code** (typically `4xx`, e.g., `451 Temporary failure`).
2. **Delay Enforcement** – A legitimate MTA, following the SMTP specification, will **queue the message** and automatically retry delivery after a configurable back‑off period (often a few minutes to an hour).
3. **Second (or subsequent) Attempt** – If the same tuple re‑appears after the configured delay, the receiving MTA recognises it as a repeat and **accepts the message** (responds with `250 OK`). The tuple is then cached for a longer period (hours to days) so that future mail from the same source is delivered without delay.

### Why it works

* **Spam bots rarely implement the retry logic** required by the SMTP standard; many simply give up after the first temporary failure, causing the message to be dropped.
* **Legitimate MTAs** always honour the retry, so genuine mail eventually passes through after the brief postponement.
* The temporary block also provides an opportunity to collect additional reputation information (e.g., DNSBL checks) before allowing the sender.

### Typical Parameters

| Parameter | Typical Value | Purpose |
|-----------|---------------|---------|
| `greylist_timeout` | 5‑30 minutes | How long to wait before accepting a repeat attempt |
| `whitelist_ttl` | 24‑72 hours | How long a successful tuple stays trusted |
| `blacklist_ttl` | 1‑2 weeks | How long a repeatedly failing tuple is blocked |

### Limitations

* It introduces a **delivery delay** for first‑time legitimate senders (e.g., new contacts, mailing lists).
* Some spammers have adapted by implementing proper SMTP retry logic, which reduces effectiveness.
* It can be bypassed by **spam relays that use a large pool of IPs**, because each IP appears as a new source.

Overall, greylisting is a simple, low‑cost method that, when combined with other filters, significantly reduces spam volume while preserving most legitimate mail.

## Earlier part 2

## Question 2 (1 point)

How could a spammer circumvent greylisting? Explain.

## How to submit

Write your complete answer to `/app/answers/2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# How a Spammer Can Circumvent Greylisting

Greylisting relies on three pieces of information (the *tuple*) – the sending host IP address, the envelope **MAIL FROM** address, and the envelope **RCPT TO** address.  A legitimate MTA will retry delivery after a temporary 4xx rejection, whereas many spam bots give up.  A spammer can undermine this assumption in several ways:

## 1. Implement Correct SMTP Retry Logic

* **What the spammer does:**  Program their spam‑sending software to respect the SMTP specification and retry the same tuple after the greylist timeout (often 5‑30 minutes).
* **Why it works:**  The receiving greylisting server sees a repeated attempt with the identical tuple and therefore accepts the message, just as it does for a legitimate sender.
* **Implication:**  Once a spammer adds a proper retry loop, greylisting loses its primary distinguishing factor.

## 2. Use a Large, Rotating Pool of IP Addresses (Botnet or Cloud‑Based Relays)

* **What the spammer does:**  Send each message from a different IP address while keeping the envelope sender and recipient constant.
* **Why it works:**  Greylisting treats each new IP as a new source, so the first attempt from that IP is delayed.  By rotating IPs and sending a fresh message after the delay (or simply sending the next message from another IP), the spammer avoids the need to retry from the same IP.
* **Counter‑measure:**  Some greylisting implementations also consider the /24 prefix or apply *IP reputation* checks, but a sufficiently large and diverse botnet can still bypass these heuristics.

## 3. Pre‑warm the Greylist (Whitelist‑Seeding)

* **What the spammer does:**  Prior to a campaign, the spammer sends a small number of benign messages (or “probe” messages) from the same IP‑sender‑recipient tuple to get the tuple whitelisted.
* **Why it works:**  Once the tuple is stored in the greylist cache (often for 24‑72 h), subsequent spam from the same tuple passes instantly because the server no longer treats it as unknown.
* **Practicality:**  This can be automated by a botnet controller that monitors when a tuple is accepted and then ramps up the real spam volume.

## 4. Spoof Trusted Relays / Use Open Relays

* **What the spammer does:**  Route spam through a mail server that is already whitelisted (e.g., a compromised corporate mail server, an open relay, or a third‑party bulk‑mail service).
* **Why it works:**  The tuple now contains the IP of a trusted host that has previously passed greylisting for that sender/recipient pair, so the message is delivered without delay.
* **Note:**  This is a classic “spam‑through‑trusted‑relay” technique, unrelated to the spammer’s own infrastructure.

## 5. Manipulate the Tuple Elements

| Tuple element | Circumvention technique |
|---------------|--------------------------|
| **IP address** | Use a *stable* IP (e.g., a compromised server) that has already been whitelisted, or employ *IP‑address padding* (multiple MX records that resolve to the same IP) so retries appear to come from the same source. |
| **MAIL FROM** | Use a *fixed* envelope sender that the victim has previously corresponded with, ensuring the tuple already exists in the whitelist. |
| **RCPT TO** | Target recipients that have already received mail from the spammer’s chosen sender, creating a pre‑existing tuple. |

By controlling any of these dimensions, the attacker can generate a tuple that the greylisting system already trusts.

## 6. Exploit Implementation Weaknesses

* **Short timeout values:**  If the greylist timeout is set very low (e.g., a few seconds), a spammer can simply wait that period before retrying, which is trivial for an automated bot.
* **Stateless or per‑session greylisting:**  Some implementations forget tuples after a server restart.  Re‑starting the receiving MTA frequently can effectively “reset” the greylist, allowing the spammer to repeat the initial rejection.

---

### Bottom‑Line Summary

A spammer can bypass greylisting by **behaving like a legitimate MTA** (retrying after a temporary failure) or by **manipulating the tuple** so that the receiving server already trusts it.  Large rotating IP pools, pre‑warming the cache, using compromised or open relays, and exploiting short or resettable timeouts are the most common practical work‑arounds.

---

*All claims are based on standard SMTP behavior and known greylisting evasion techniques described in the literature on email spam mitigation.*
