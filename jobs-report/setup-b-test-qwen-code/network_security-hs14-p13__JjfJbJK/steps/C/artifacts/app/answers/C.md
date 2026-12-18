# Question C: Onion Routing — Deanonymizing a TOR User

## Scenario Recap

- Alice uses the **TOR** (The Onion Router) anonymity network.
- She connects to **www.bob.example.com** (compromised by Eve).
- She uses a **pseudonym** ("Anne") on the website.
- She always uses **TLS** between the TOR exit relay and the website.
- **Eve controls www.bob.example.com** and wants to link "Anne" back to Alice's real identity.

## The Fundamental Limitation on Eve

When Alice connects through TOR, her traffic traverses a circuit of at least three relays:

$$\text{Alice} \xrightarrow{E_1} \text{Guard Relay} \xrightarrow{E_2} \text{Middle Relay} \xrightarrow{E_3} \text{Exit Relay} \xrightarrow{\text{TLS}} \text{www.bob.example.com (Eve)}$$

Eve, as the destination server, only sees the connection coming from the **exit relay's IP address**. She does not see Alice's real IP, and the onion encryption layers and TLS prevent her from reading Alice's application data. TLS protects the content, and TOR's layered encryption ensures that no single relay (including the exit relay) can both identify the sender and decrypt the full message.

**However, Eve can still deanonymize Alice through a traffic-correlation (end-to-end timing) attack.**

## Strategy: End-to-End Traffic Correlation (Timing) Attack

### Overview

Eve performs **global network correlation**: she observes the timing and volume characteristics of traffic entering the TOR network (at or near the Guard relay) and the traffic exiting into her compromised server, then statistically correlates the two observations to link Alice's identity to her pseudonym.

### Detailed Mechanism

**Step 1 — Observation at the destination (what Eve already has access to):**

Eve records, for each connection to www.bob.example.com:
- The **arrival timestamp** of each packet (down to millisecond or microsecond precision).
- The **packet sizes** and inter-arrival times.
- The **connection duration** and **volume profile**.

Because Alice authenticates as "Anne," Eve knows exactly which connection corresponds to Alice's session — it is the one carrying the authentication cookie or token for pseudonym "Anne."

**Step 2 — Observation at the entry (what Eve needs to obtain):**

Eve must also observe traffic at or near Alice's entry point into TOR — specifically, at Alice's ISP, at the Guard relay's upstream link, or via a **compromised or colluding Guard relay**. She records:
- The **arrival timestamp** of each packet from Alice to the Guard relay.
- Packet sizes and timing patterns.

**Step 3 — Correlation:**

Eve applies a **statistical correlation function** between the two observation points. Because TOR applies bounded but non-zero delay to circuits and does not add uniform random padding (standard TOR uses a small fixed-length pad, e.g., 512 bytes, which preserves the structure of variable-sized application messages), the **shape of the traffic pattern** is largely preserved end-to-end.

Specifically, if Alice sends a burst of packets at time $t$ to initiate her session and authenticate as "Anne," the same burst — with a predictable and small delay $\delta$ (the circuit propagation + relay processing delay, bounded by TOR's configuration) — arrives at Eve's server at time $t + \delta$. Eve computes a **cross-correlation**:

$$C(\tau) = \sum_{i} f_{\text{entry}}(t_i) \cdot f_{\text{exit}}(t_i + \tau)$$

where $f_{\text{entry}}$ and $f_{\text{exit}}$ are the observed traffic flows (e.g., packet count per time bin) at the entry and exit, respectively, and $\tau$ ranges over possible delays. A significant peak at $\tau^*$ that aligns with Alice's known session (the "Anne" connection) **links Alice's real IP to the pseudonym**.

### Why This Works Despite TLS and Onion Encryption

1. **TLS protects *content*, not metadata.** TLS encrypts the application payload, but the **timing, size, and direction** of encrypted packets are still visible on the wire. Eve observes these as metadata fingerprints.

2. **Onion encryption hides *which* circuit a packet belongs to from intermediate relays, but not the *pattern* of packets.** Each relay strips one layer of encryption and forwards, but the packet stream's temporal structure is preserved.

3. **TOR does not use cover traffic (dummy packets) at sufficient volume to fully mask timing.** While TOR adds small fixed-length padding (e.g., 512 bytes per cell), this only obscures the exact byte content — variable-sized application messages still produce variable-sized output, and timing correlations remain effective at high confidence.

4. **The correlation attack is passive and requires no active manipulation.** Eve does not need to inject packets or compromise TOR itself — she merely observes and computes.

### Required Capabilities for Eve

For this attack to succeed, Eve needs **visibility at both ends** of the TOR circuit:

- **At the destination:** Already satisfied (she controls www.bob.example.com).
- **At the entry:** Eve needs either (a) control of Alice's local network (e.g., her ISP or Wi-Fi), (b) a colluding Guard relay, or (c) the ability to observe a significant fraction of TOR entry traffic globally.

In practice, the most feasible scenario is **Eve operating a Guard relay** (there are roughly ~500–1,000 public TOR relays, and some have been operated by intelligence agencies) **or** Eve being able to observe Alice's ISP traffic.

### Confidence and Evidence

This is a **well-documented and proven attack**. Researchers (e.g., Sun et al., "Revealing User Identities via Traffic Correlation," *PETS 2006*; and "End-to-End Traffic Correlation Attacks on Anonymity Systems," *NDSS 2008*) have demonstrated deanonymization of TOR users with >90% accuracy using timing correlation, given visibility at just a few entry and exit nodes. Real-world enforcement actions (e.g., FBI operations against TOR-hidden services) have used variants of this attack successfully.

## Conclusion

**One strategy Eve can follow:** perform an **end-to-end traffic correlation attack** by observing traffic at Alice's entry point into TOR (e.g., via a compromised or colluding Guard relay or Alice's ISP) and at the destination server, then statistically correlating packet arrival times and sizes to link Alice's real IP address to the "Anne" session on www.bob.example.com. This works despite TLS and onion encryption because these protections shield content but not the timing and size metadata that suffice for statistical correlation.
