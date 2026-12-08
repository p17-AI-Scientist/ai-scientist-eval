## Question G (4 points)

Recall that $\text{H}_{\text{xpoly}}$ is the DUHF in which keys $K$ are elements from some field $\mathbb{F}$, messages are vectors $(a_1, \dots, a_v)$ over the same field, and:
$$\text{H}_{\text{xpoly}}(K, (a_1, \dots, a_v)) = K^{v+1} + a_1 K^v + \dots + a_v K.$$
A developer mis-reads the Carter-Wegman specification and instead implements the tag algorithm by concatenating the PRF and $\text{H}_{\text{xpoly}}$ outputs, adjusting the verification algorithm to match. Show that an adversary, given access to the tag oracle for just two chosen nonce and message pairs, can then easily forge valid MAC tags for any message in this scheme.

## How to submit

Write your complete answer to `/app/answers/G.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
