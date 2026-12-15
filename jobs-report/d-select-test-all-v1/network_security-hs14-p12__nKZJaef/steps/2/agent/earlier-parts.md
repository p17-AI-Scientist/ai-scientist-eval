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
