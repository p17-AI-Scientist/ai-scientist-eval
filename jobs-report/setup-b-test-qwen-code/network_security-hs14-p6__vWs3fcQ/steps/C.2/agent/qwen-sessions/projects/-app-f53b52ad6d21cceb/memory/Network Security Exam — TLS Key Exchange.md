---
name: Network Security Exam — TLS Key Exchange
description: User is taking a university Network Security exam; current exam section covers TLS topics including key exchange mechanisms, certificate pinning, certificate transparency, HTTP vs HTTPS attacks, and certificate signing requests (CSRs)
type: project
category: task_summary
keywords:
  - "Network Security exam"
  - "TLS key exchange"
  - "perfect forward secrecy"
  - "RSA key transport"
  - "Diffie-Hellman"
  - "certificate pinning"
  - "certificate transparency"
  - "HTTP vs HTTPS attacks"
  - "SSL stripping"
  - "certificate signing request"
  - "CSR"
usage_scenarios:
  - answering follow-up exam questions on TLS
  - providing context-aware exam assistance
  - building on prior TLS key exchange answers
---

User is enrolled in a university **Network Security** course and is currently taking a written exam. The current exam section (Topic: TLS) covers the following parts:

- **Question A.1** (1 point): Explain perfect forward secrecy (PFS) for TLS — covered by ephemeral Diffie–Hellman key exchange (DHE/ECDHE) with per-session key generation and discard.
- **Question A.2** (1 point): Explain the main difference between RSA key transport and DH-based key exchange — RSA transmits a one-sided pre-master secret encrypted with the server's static public key; DH jointly computes the shared secret without transmission.
- **Question B.1** (1 point): Explain the idea behind certificate pinning — binding a client to a specific public key or certificate, overriding the general CA trust model.
- **Question B.2** (2 points): Certificate transparency (CT) true/false assessment — answers: (1) CT is the solution to root CA abuse → **False** (detection-only, not prevention); (2) CT documents all issued certificates → **True**; (3) A malicious CA can prevent another CA from publishing an issued certificate to a CT log → **True** (CA controls its own CT submissions); (4) CT makes the CA accountable for mis-issued certificates → **True** (permanent public audit trail enables CA/Browser Forum enforcement).
- **Question C.1** (2 points): Attacks on HTTP vs HTTPS — typing `http://www.x.com` exposes the user to MitM attacks (SSL stripping, fake redirects, DNS spoofing) during the unencrypted redirect phase, while `https://www.x.com` establishes TLS from the start, providing encryption and server authentication.
- **Question C.2** (1 point): Certificate Signing Request (CSR) contents — a CSR contains the applicant's public key (to be embedded in the certificate) and a digital signature over the CSR created with the applicant's private key (proving possession); the private key itself is never transmitted.

Answers are submitted as Markdown files under `/app/answers/`.
