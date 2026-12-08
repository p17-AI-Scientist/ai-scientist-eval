A nonce-based MAC scheme consists of three algorithms \(( \mathrm{KGen}, \mathrm{Tag}, \mathrm{Vfy})\) together with nonce, message, key, and tag spaces \(\mathcal N\), \(\mathcal M\), \(\mathcal K\), and \(\mathcal T\).

- \(\mathrm{KGen}(1^\lambda)\to K\): a probabilistic key-generation algorithm that takes the security parameter \(\lambda\) and outputs a key \(K\in\mathcal K\).
- \(\mathrm{Tag}(K,N,M)\to T\): a deterministic tagging algorithm that takes a key \(K\in\mathcal K\), a nonce \(N\in\mathcal N\), and a message \(M\in\mathcal M\), and outputs a tag \(T\in\mathcal T\). The nonce is public and is not required to be secret.
- \(\mathrm{Vfy}(K,N,M,T)\to b\): a deterministic verification algorithm that takes \((K,N,M,T)\) and outputs \(b\in\{0,1\}\), where \(b=1\) means “accept” and \(b=0\) means “reject.”

**Correctness.** The scheme is correct if, for every key \(K\) that can be output by \(\mathrm{KGen}(1^\lambda)\), every nonce \(N\in\mathcal N\), and every message \(M\in\mathcal M\),
\[
\mathrm{Vfy}\bigl(K,N,M,\mathrm{Tag}(K,N,M)\bigr)=1.
\]
Equivalently, honestly generated tags always verify under the same key, nonce, and message.

Correctness does not require nonces to be unique, but security of a nonce-based MAC typically additionally requires that the same nonce is not reused with the same key in the security experiment.
