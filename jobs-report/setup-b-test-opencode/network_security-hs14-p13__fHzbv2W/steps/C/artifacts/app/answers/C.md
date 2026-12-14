# Question C: Onion Routing and Pseudonymity — Deanonymization Strategy (2 points)

## Setup

- **Alice** uses the TOR anonymity network to connect to `www.bob.example.com`.
- Alice identifies herself to the website with the pseudonym **"Anne"**.
- All traffic between Alice and the website is protected by TLS.
- **Eve** operates (compromises) `www.bob.example.com`, i.e., Eve is the **destination server**.

Eve can observe:
- The precise **timestamp**, **packet sizes**, and **timing patterns** of the connection arriving from the TOR **exit node**.
- The HTTP-level data sent by "Anne" (session cookies, headers, POST bodies) once TLS terminates on her server.

What Eve **cannot** directly observe is:
- Alice's real IP address (the connection arrives from the exit node's IP).
- The contents of the TLS-encrypted payload between Alice and the exit node.
- The full TOR circuit path (no single node knows more than two hops).

## Strategy: Run a Malicious Entry/Guard Node and Perform Traffic-Correlation

Eve can link Alice's pseudonym back to her real identity by running her own TOR **entry (guard) node** and performing a **timing-based traffic correlation attack**. Here is the step-by-step procedure:

### Step 1 — Operate a Malicious TOR Entry Node

Eve sets up and advertises a TOR entry node (guard node). A fraction of TOR circuits will route through Eve's node as their first hop. She records every packet entering her node: the **source IP**, the **timestamp**, and the **traffic volume and pattern** for each connection.

### Step 2 — Record the Connection at Her Server

When "Anne" visits `www.bob.example.com`, Eve records on her server:
- The exact **arrival timestamp** (to high precision, e.g., microsecond resolution).
- The **sequence of packet sizes** and inter-arrival times of the HTTP request and any subsequent TLS traffic.
- The identifying cookie or session token corresponding to the pseudonym "Anne".

### Step 3 — Correlate Entry-Node Traffic with Exit-Node Traffic

Eve now compares the two datasets:

1. From her **entry node**, she identifies all connections whose **timing and traffic volume** match the pattern of the request she observed on her server.
2. She looks for a connection that entered her entry node from some IP address at approximately the same time that the corresponding traffic exited through some exit node and arrived at her server.

Since TOR circuits typically connect a single circuit end-to-end, the traffic entering at the entry node from a particular client will be the traffic that eventually arrives at the destination server. By matching the **timing and volume profile** of the two flows — accounting for the propagation delay and processing overhead of the TOR middle node — Eve can identify which entry-node connection corresponds to the request arriving at her server.

### Step 4 — Map Source IP to Identity

If the correlated entry-node traffic came from Alice's IP address, Eve knows that Alice is the person behind the pseudonym "Anne."

## Why TLS Does Not Prevent This Attack

TLS protects the **content** of the communication and hides it from intermediate TOR nodes. However, TLS does **not** hide:
- The **timing** of when the connection starts and how data flows in.
- The **volume** of data (lengths of requests, responses, and their inter-arrival gaps).
- The **source IP** of the traffic entering the TOR network at the entry node.

A global passive adversary (or anyone who can observe both ends of the TOR circuit) can correlate these side-channel features with high accuracy. In fact, research has shown that even with TLS and padding, traffic correlation attacks can deanonymize users with accuracy rates exceeding 90% when sufficient data is collected.

## Why This Strategy Works Despite Onion Encryption

Onion encryption ensures that:
- The **entry node** knows the client's IP but not the destination.
- The **exit node** knows the destination but not the client's IP.
- No single TOR node knows both the client and the destination.

Eve's strategy **circumvents this protection** by operating at **both ends** of the attack surface: her TOR entry node sees the client's IP, and her web server sees the destination interaction. By correlating the two observations using timing and traffic analysis, she bridges the gap that onion routing was designed to keep open.

## Summary

Eve's deanonymization strategy is:

> **Run a malicious TOR entry node, record incoming traffic with its source IP and timing profile, then correlate that data with the timing and traffic volume of the request she observes arriving at her server from a TOR exit node. If the patterns match, the source IP at the entry node is Alice's real identity, linked to the pseudonym "Anne."**

This is one of the most well-known and effective attacks against TOR and is the primary reason why the TOR community recommends against using TOR for high-risk activities where an adversary with entry-observer capability (or a globally passive adversary) is a realistic threat model.
