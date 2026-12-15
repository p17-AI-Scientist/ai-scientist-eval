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
