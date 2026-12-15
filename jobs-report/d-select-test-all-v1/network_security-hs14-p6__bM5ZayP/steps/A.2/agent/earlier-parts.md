# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: TLS (8 points)

# Question A: Key Exchange Mechanism Analysis

## Question A.1 (1 point)

Briefly explain the principle to achieve perfect forward secrecy (PFS) for TLS connections.

## How to submit

Write your complete answer to `/app/answers/A.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

Perfect Forward Secrecy (PFS) in TLS connections is achieved through the use of ephemeral key exchange mechanisms. The principle involves generating a unique session key for each connection, ensuring that the compromise of long-term keys does not jeopardize the confidentiality of past sessions. This is typically accomplished using ephemeral Diffie-Hellman (DHE) or Elliptic Curve Ephemeral Diffie-Hellman (ECDHE) key exchange. In these mechanisms, a temporary key pair is generated for each session, and the session key is derived from the ephemeral keys. Even if an attacker obtains the long-term private key of a server, they cannot derive the session keys used in previous connections, thus maintaining the secrecy of past communications.
