---
name: Network Security Exam — TLS Key Exchange
description: User is taking a university Network Security exam; current exam section covers TLS topics including key exchange mechanisms and certificate pinning
type: project
category: task_summary
keywords:
  - "Network Security exam"
  - "TLS key exchange"
  - "perfect forward secrecy"
  - "RSA key transport"
  - "Diffie-Hellman"
  - "certificate pinning"
usage_scenarios:
  - answering follow-up exam questions on TLS
  - providing context-aware exam assistance
  - building on prior TLS key exchange answers
---

User is enrolled in a university **Network Security** course and is currently taking a written exam. The current exam section (Topic: TLS) covers the following parts:

- **Question A.1** (1 point): Explain perfect forward secrecy (PFS) for TLS — covered by ephemeral Diffie–Hellman key exchange (DHE/ECDHE) with per-session key generation and discard.
- **Question A.2** (1 point): Explain the main difference between RSA key transport and DH-based key exchange — RSA transmits a one-sided pre-master secret encrypted with the server's static public key; DH jointly computes the shared secret without transmission.
- **Question B.1** (1 point): Explain the idea behind certificate pinning — binding a client to a specific public key or certificate, overriding the general CA trust model.

Answers are submitted as Markdown files under `/app/answers/`.
