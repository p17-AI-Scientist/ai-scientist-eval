The problem asks for a sketch proof of the generic security of the Encrypt-then-MAC (EtM) composition.
I need to define the security assumptions and then prove that EtM is IND-CPA and INT-CTXT secure if the underlying encryption is IND-CPA and the underlying MAC is INT-CTXT.

Assumptions:
1. The encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ is IND-CPA secure.
2. The MAC scheme $\Pi_M = (\text{KGen}_M, \text{Tag}_M, \text{Vfy}_M)$ is INT-CTXT secure (unforgeable under chosen message attacks, usually just requires the MAC to be secure, INT-CTXT is sufficient).

Proof sketch outline:
Let $\Pi_{\text{EtM}}$ be the composed scheme.
We need to prove two things:
1. $\Pi_{\text{EtM}}$ is IND-CPA secure.
2. $\Pi_{\Pi_{\text{EtM}}}$ is INT-CTXT secure.

Proof for INT-CTXT:
- An adversary $\mathcal{A}$ against $\Pi_{\text{EtM}}$ produces a valid ciphertext $(c^*, t^*)$ that was not queried.
- The encryption oracle in $\Pi_{\text{EtM}}$ computes $c \leftarrow \text{Enc}_E(k_E, m)$ and $t \leftarrow \text{Tag}_M(k_M, c)$.
- Since $(c^*, t^*)$ is a valid forgery, $\text{Vfy}_M(k_M, (c^*, t^*)) = 1$ and $(c^*, t^*)$ was not output by the encryption oracle.
- We can construct an adversary $\mathcal{B}$ against the INT-CTXT security of $\Pi_M$.
- $\mathcal{B}$ plays the role of the challenger for $\Pi_{\text{EtM}}$. It generates keys, provides the encryption oracle.
- When $\mathcal{A}$ outputs $(c^*, t^*)$, $\mathcal{B}$ outputs $(c^*, t^*)$ as its own forgery for $\Pi_M$.
- Since $\mathcal{A}$ did not query the encryption oracle for $c^*$, $\mathcal{B}$ did not query the MAC oracle for $c^*$. Thus, $(c^*, t^*)$ is a valid forgery for $\Pi_M$.
- This proves $\Pi_{\text{EtM}}$ is INT-CTXT secure.

Proof for IND-CPA:
- An adversary $\mathcal{A}$ against $\Pi_{\text{EtM}}$ tries to distinguish encryptions of $m_0$ and $m_1$.
- The encryption oracle returns $(c, t)$ where $c = \text{Enc}_E(k_E, m)$ and $t = \text{Tag}_M(k_M, c)$.
- We use a sequence of games (hybrid argument).
- Game 0: The real IND-CPA game. $\mathcal{A}$ gets $(c^*, t^*)$ where $c^* = \text{Enc}_E(k_E, m_b)$ and $t^* = \text{Tag}_M(k_M, c^*)$.
- Game 1: Replace the MAC tags with random strings $r$. The oracle returns $(c, r)$ where $c = \text{Enc}_E(k_E, m)$ and $r$ is random.
  - Since the MAC is only used to authenticate $c$, and we only care about IND-CPA (distinguishing $m_0$ from $m_1$), the values of the tags do not depend on $m_b$. Wait, the tags depend on $c$, which depends on $m_b$.
  - Let's re-evaluate. The tag $t$ is computed on $c$. The adversary sees $(c, t)$.
  - If the MAC is secure (specifically, the tags are indistinguishable from random, or we use the property that the MAC doesn't leak info about $c$), we can change the tags.
  - Actually, the standard proof for EtM IND-CPA relies on the fact that the MAC is computed on the ciphertext, so it doesn't help distinguish $c$ from random.
  - Let's refine Game 1. The encryption oracle returns $c = \text{Enc}_E(k_E, m)$ and $t = \text{Tag}_M(k_M, c)$.
  - In Game 1, the oracle returns $c = \text{Enc}_E(k_E, m)$ and $t = \text{Random}()$.
  - The advantage difference is bounded by the PRF security of the MAC, or simply the unforgeability isn't enough for IND-CPA, we need the MAC to be a PRF? No, usually we assume the MAC is a PRF or we use the fact that the MAC is computed on the ciphertext.
  - Wait, the problem says "Sketch proof". I should state that we assume the MAC is a secure PRF, or simply rely on the fact that since the tag is computed on the ciphertext, it doesn't help distinguish the plaintexts.
  - Actually, if the MAC is just INT-CTXT, it might not be a PRF. But for EtM, we usually assume the MAC is a PRF to prove IND-CPA, OR we can prove IND-CPA if the MAC is just a MAC?
  - Let's check standard literature (e.g., Bellare/Rogaway). EtM is IND-CPA if Enc is IND-CPA and MAC is INT-CTXT?
  - No, EtM is IND-CPA if Enc is IND-CPA and MAC is a PRF. Or if Enc is IND-CPA and MAC is INT-CTXT, EtM is IND-CCA? No.
  - Let's think: If the MAC leaks information about the ciphertext, and the ciphertext encrypts the message, the MAC might leak information about the message.
  - However, in EtM, the MAC is computed on $c$. If the MAC is just a secure MAC (INT-CTXT), it doesn't necessarily hide information about $c$. But if it's a standard construction (like HMAC), it's a PRF.
  - To be safe, I will state the assumption: "We assume the MAC scheme is a secure Pseudorandom Function (PRF) or that the tags are pseudorandom." Or I can say "We assume the MAC is INT-CTXT and the tags are indistinguishable from random strings (i.e., the MAC is a PRF)."
  - Actually, a standard result is that EtM is IND-CPA if Enc is IND-CPA and MAC is INT-CTXT? No, that's not true if the MAC is something like `Tag(m) = m`. Then `c = Enc(m)`, `Tag = m`. The adversary sees `m` and `c`, breaking IND-CPA. So the MAC must not leak information about $m$. Since `Tag` is on `c`, `Tag` must not leak information about `c`. Thus, the MAC must be a PRF (or at least have the property that tags are indistinguishable from random).
  - I will state: Assumptions: $\Pi_E$ is IND-CPA secure. $\Pi_M$ is INT-CTXT secure and its tags are indistinguishable from random strings (i.e., $\Pi_M$ is a secure PRF).
  - Wait, is it possible to prove EtM is IND-CPA with just INT-CTXT MAC? No, as shown by `Tag(c) = c`. Then EtM outputs `(c, c)`, revealing `c` and thus `m`. So the MAC must be a PRF.
  - I will proceed with the hybrid argument.
  - Game 0: Real EtM IND-CPA game.
  - Game 1: Replace MAC tags with random strings. Advantage difference is negligible by PRF security of MAC.
  - Game 2: Since tags are random and independent of $c$, they give no info about $m_b$. The adversary only sees $c^*$. Advantage difference is bounded by IND-CPA security of $\Pi_E$.
  - Thus, EtM is IND-CPA secure.

Let's write this down clearly.

**Security Assumptions:**
1. $\Pi_E$ is IND-CPA secure.
2. $\Pi_M$ is INT-CTXT secure.
3. $\Pi_M$ is a secure PRF (i.e., its tags are indistinguishable from random strings). Note: While INT-CTXT guarantees unforgeability, IND-CPA of the composition requires the MAC to not leak information about the ciphertext, which is captured by the PRF assumption (or a variant like "MAC with pseudorandom tags").

**Proof Sketch for INT-CTXT:**
- Let $\mathcal{A}$ be an adversary that breaks the INT-CTXT security of $\Pi_{\text{EtM}}$ with non-negligible advantage. $\mathcal{A}$ outputs a valid forgery $(c^*, t^*)$ such that $c^*$ was never queried to the encryption oracle.
- We construct an adversary $\mathcal{B}$ against the INT-CTXT security of $\Pi_M$.
- $\mathcal{B}$ simulates the EtM environment for $\mathcal{A}$. $\mathcal{B}$ generates $(k_E, k_M)$ and gives $k_E, k_M$ to $\mathcal{A}$ (or uses the keys as needed).
- When $\mathcal{A}$ queries the EtM encryption oracle on $m$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_E(k_E, m)$ and $t \leftarrow \text{Tag}_M(k_M, c)$. To simulate the MAC oracle for $\Pi_M$, $\mathcal{B}$ can just pass $c$ to its own MAC oracle if needed, but here $\mathcal{B}$ knows $k_M$, so it computes $t$ itself. Wait, in the INT-CTXT game for $\Pi_M$, $\mathcal{B}$ has access to a MAC oracle $\mathcal{O}_{\text{tag}}$.
- Actually, it's simpler: $\mathcal{B}$ plays the INT-CTXT game for $\Pi_M$. $\mathcal{B}$ receives $k_M$ (or has oracle access). Let's say $\mathcal{B}$ has oracle access. $\mathcal{B}$ generates $k_E$ itself.
- $\mathcal{B}$ runs $\mathcal{A}(k_E, k_M)$. When $\mathcal{A}$ queries encryption of $m$, $\mathcal{B}$ computes $c \leftarrow \text{Enc}_E(k_E, m)$ and $t \leftarrow \mathcal{O}_{\text{tag}}(c)$. $\mathcal{B}$ returns $(c, t)$ to $\mathcal{A}$.
- When $\mathcal{A}$ outputs a forgery $(c^*, t^*)$, $\mathcal{B}$ outputs $(c^*, t^*)$ as its forgery for $\Pi_M$.
- Since $\mathcal{A}$'s forgery is valid, $\text{Vfy}_M(k_M, (c^*, t^*)) = 1$. Also, since $c^*$ was never output by the EtM oracle, $c^*$ was never queried to the MAC oracle by $\mathcal{B}$.
- Thus, $\mathcal{B}$ wins the INT-CTXT game for $\Pi_M$ with the same probability as $\mathcal{A}$ wins the INT-CTXT game for $\Pi_{\text{EtM}}$.
- This proves $\Pi_{\text{EtM}}$ is INT-CTXT secure.

**Proof Sketch for IND-CPA:**
- Let $\mathcal{A}$ be an adversary against the IND-CPA security of $\Pi_{\text{EtM}}$.
- We define a sequence of games:
  - **Game 0:** The real IND-CPA experiment for $\Pi_{\text{EtM}}$. $\mathcal{A}$ submits $m_0, m_1$. Challenger picks $b$, returns $(c^*, t^*)$ where $c^* = \text{Enc}_E(k_E, m_b)$ and $t^* = \text{Tag}_M(k_M, c^*)$.
  - **Game 1:** Identical to Game 0, except the MAC tags are generated using a truly random function instead of the MAC algorithm. That is, the oracle returns $(c, t)$ where $t$ is a uniformly random string.
    - The difference between Game 0 and Game 1 is bounded by the advantage of a PRF adversary $\mathcal{D}$ against $\Pi_M$. $\mathcal{D}$ distinguishes the real MAC tag from a random string.
  - **Game 2:** In Game 1, the tags $t$ are random and independent of $c$. Since the tags contain no information about $c$ (and thus no information about $m_b$), the adversary's view is identical to an adversary that only sees $c^* = \text{Enc}_E(k_E, m_b)$.
    - The difference between Game 1 and Game 2 is bounded by the IND-CPA advantage of an adversary against $\Pi_E$. This adversary simulates the EtM game but ignores the random tags.
- By the triangle inequality, the advantage of $\mathcal{A}$ against $\Pi_{\text{EtM}}$ is negligible if the advantage of $\mathcal{D}$ against the PRF $\Pi_M$ and the advantage of the simulator against $\Pi_E$ are negligible.
- Thus, $\Pi_{\text{EtM}}$ is IND-CPA secure.

I will structure the answer clearly with these points.
I should make sure to explicitly state the assumptions:
1. $\Pi_E$ is IND-CPA secure.
2. $\Pi_M$ is a secure PRF (for IND-CPA) and INT-CTXT (for INT-CTXT).
Note: Some definitions of MAC only require INT-CTXT, but for EtM IND-CPA, we definitely need the tags to not leak information, which implies PRF security. I will state this clearly.

Let's double check if there's any other nuance.
"Sketch proof" means I don't need every single bit of probability manipulation, but the reduction logic must be clear.
The reduction for INT-CTXT is straightforward.
The reduction for IND-CPA uses the hybrid argument.
I will write it out formally.

One detail: In the IND-CPA proof, when moving from Game 0 to Game 1, we replace `Tag_M(k_M, c)` with `Random()`. This is valid if the MAC is a PRF.
When moving from Game 1 to Game 2, since the tags are random and independent of `c`, they are independent of `m_b`. The adversary's advantage in distinguishing `m_0` from `m_1` is exactly the same as distinguishing `Enc_E(k_E, m_0)` from `Enc_E(k_E, m_1)`, which is bounded by the IND-CPA security of `Enc_E`.

This looks solid. I will generate the response.
Format: Markdown.
Content: Definitions, Assumptions, INT-CTXT Proof Sketch, IND-CPA Proof Sketch.
LaTeX for math.
Let's go.
