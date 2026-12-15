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

# Question 1: How Greylisting Works

## Answer

Greylisting is an anti-spam technique that relies on the SMTP protocol specification (RFC 5321) and a key behavioural difference between legitimate mail transfer agents (MTAs) and most spam-sending software.

### Core Principle

When a greylisting-enabled mail server receives an incoming message from an unfamiliar sender, it **temporarily rejects** the message with a temporary error code — typically SMTP 4xx (e.g., `451 4.7.1 Try again later`). This is a *temporary* failure, not a permanent (5xx) rejection, so the sending server is allowed to retry.

According to the SMTP standard, a **legitimate MTA must retry** delivering a message after receiving a temporary failure. Most MTAs implement this with exponential back-off, retrying after a short delay (often on the order of minutes).

Conversely, **most spam-sending software does not retry**. Spam bots are optimised for speed and volume: they attempt to deliver to as many addresses as possible, as quickly as possible, and typically abandon a message after a single failure.

### The Whitelisting Mechanism

The greylisting server records the triplet:

```
{ source IP address, sender email address (MAIL FROM), recipient email address (RCPT TO) }
```

When a message arrives:

1. **First encounter** — If the triplet is not known, the server returns a `4xx` temporary rejection.
2. **Retry arrives** — After a configurable waiting period (commonly 3–10 minutes), if the same triplet is seen again, the server **allows** the message through and **records** the triplet as trusted.
3. **Subsequent messages** — Future messages from the same triplet are accepted immediately without delay, as long as the entry is still valid.

Entries are typically aged out after a configurable TTL (e.g., 2–4 days), at which point the triplet re-enters the greylist, ensuring the mechanism adapts to infrastructure changes.

### Why It Is Effective

- **Legitimate MTAs** comply with SMTP retry semantics and deliver the message after the temporary rejection, albeit with a small initial delay.
- **Spam bots** generally do not retry; the single rejection causes the message to be dropped, preventing delivery.
- **Volume disparity**: Spammers send to millions of addresses at once. The small per-message delay imposed by greylisting adds up to significant cost, while volume-based campaigns lose a large fraction of their messages.

### Trade-offs

- **Delivery latency**: Legitimate senders experience a one-time delay of several minutes for new senders, which can be problematic for time-sensitive communications (e.g., transactional emails).
- **Whitelist growth**: The server's database of trusted triplets grows over time, requiring storage management and TTL policies.
- **Spoofing**: Determined attackers can bypass greylisting by retrying or by spoofing the source IP of a known legitimate sender.

## Earlier part 2

## Question 2 (1 point)

How could a spammer circumvent greylisting? Explain.

## How to submit

Write your complete answer to `/app/answers/2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question 2: How a Spammer Can Circumvent Greylisting

## Answer

A spammer can circumvent greylisting through several distinct strategies, each exploiting a different vulnerability in the greylisting mechanism. Below we detail the principal methods.

---

### 1. Implementing Retry Logic

The most straightforward circumvention is simply to **add SMTP retry support to the spam-sending software**. Greylisting's entire efficacy rests on the observation that most spam bots do not retry after a `4xx` temporary rejection. If the spammer's software:

- Receives the `4xx` response,
- Waits for the configured delay (typically 3–10 minutes, but the spammer can wait any amount),
- Then retries delivery with the same `{source IP, sender, recipient}` triplet,

the greylisting server will accept the message on the second attempt. This effectively defeats greylisting and reduces it from a blocking measure to a **delivery delay** of a few minutes — which is negligible for a spammer operating at scale but sufficient to get the message delivered.

**Why this works:** Greylisting assumes a behavioral difference (legitimate MTAs retry, spam bots do not). Once the spammer implements retry logic, that behavioural difference disappears.

**Why this matters in practice:** Modern spam toolkits and botnets increasingly include retry support. Greylisting alone is no longer sufficient as a spam defence for this reason.

---

### 2. IP Spoofing (Source Address Forgery)

A spammer can **forge the source IP address** of their spam emails to match that of a legitimate sender whose email has already been whitelisted by the target server's greylisting database. Since the greylisting whitelist is keyed on the triplet `{source IP, sender (MAIL FROM), recipient (RCPT TO)}`, a spoofed source IP that matches a known good triplet will be accepted immediately, with no greylisting delay or rejection.

**How it works:**
1. The spammer monitors or obtains the IP addresses of known legitimate senders that communicate with the target greylisting server.
2. When sending spam to that target server, the spammer sets the source IP in the TCP/IP header to match one of those known senders.
3. The greylisting server sees the triplet as already-whitelisted and delivers the message instantly.

**Limitations:** The receiving server can partially mitigate this by verifying the source IP against **SPF (Sender Policy Framework)**, **IP reverse DNS (PTR)** records, and other authenticity checks. If those checks are in place, spoofed IPs will be rejected regardless of the greylisting whitelist. However, if SPF is not deployed or not enforced, spoofing is effective.

---

### 3. Graylist Harvesting (Pre-warming Whitelist Entries)

A spammer can engage in a deliberate **pre-warming campaign** to build up whitelist entries at greylisting servers before launching their spam operation:

1. **Phase 1 — Test sends:** The spammer sends small numbers of test messages (or actual spam) to the target greylisting server(s). Each test triggers the greylisting mechanism, but because the spammer includes retry logic, the second attempt is accepted, and the triplet is whitelisted.
2. **Phase 2 — High-volume delivery:** Once the relevant triplets are cached, the spammer sends its high-volume spam campaigns. These messages are accepted immediately without delay or rejection.

**Why this works:** Greylisting only protects against *new* triplets. Once a triplet has been whitelisted, it remains trusted until the entry expires (typically 2–4 days). The spammer simply converts greylisting from a barrier into a setup cost.

**Mitigation:** Greylisting implementations can reduce the TTL, but this trades off against the delivery latency for legitimate senders.

---

### 4. Routing Through Legitimate MTA Infrastructure (Compromised Relays)

A spammer can **route spam through servers that already have established trust relationships** with the target greylisting server:

- **Compromised machines:** The spammer infects machines (via malware, botnets, etc.) that are legitimate email users. These machines already have whitelisted triplets with mail servers the spammer communicates with.
- **Open relays or misconfigured MTAs:** Though largely rare today, open relays can be abused to forward spam through legitimate SMTP infrastructure.
- **Legitimate email service providers:** If the spammer controls or compromises an account on a legitimate email service (e.g., Gmail, a corporate mail system), the spam exits through that service's IPs, which may already be whitelisted.

**Why this works:** The greylisting server sees the triplet as originating from a known, trusted IP address.

---

### 5. Slow-and-Low Campaign Design

A spammer can **spread their campaign over a very long period** across many source IPs and many recipients, so that:

- Each individual triplet is sent only once or twice, making whitelisting less effective (since each new recipient generates a different triplet),
- The total volume per triplet/IP is low enough to avoid detection by other spam filters,
- By the time greylisting entries expire and need re-verification, the spammer has already moved on to new triplets.

This is essentially a **distributed, low-rate variant** that minimises the cost of retrying while still delivering the spam.

---

## Summary

| Method | Core Exploit | Greylisting Effect |
|--------|-------------|---------------------|
| Retry logic | Removes the behavioural distinction greylisting depends on | Defeated entirely; only a delay remains |
| IP spoofing | Forges the IP component of the triplet | Accepts spoofed spam as if from a whitelisted sender |
| Pre-warming | Converts greylisting delay into a setup cost | Defeated; whitelist is harvested proactively |
| Compromised relays | Uses whitelisted infrastructure as an exit point | Accepts spam through trusted IPs |
| Slow-and-low | Dilutes per-triplet volume to avoid accumulation | Partially mitigates; delivery is slower but succeeds |

**Conclusion:** Greylisting is an effective but incomplete spam defence. It raises the cost of spam delivery (latency, infrastructure requirements) but does not fundamentally prevent determined spammers, especially those with sufficient resources to implement retries, spoof IPs, or abuse legitimate infrastructure. In practice, greylisting should be combined with other spam mitigations (SPF, DKIM, DMARC, content filtering, reputation-based filters) for effective defence.
