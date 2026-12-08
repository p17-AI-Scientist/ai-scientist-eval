A **nonce-based MAC scheme** consists of three algorithms \((\mathrm{KGen},\mathrm{Tag},\mathrm{Vfy})\) together with finite sets
\[
\mathcal K \quad\text{(keys)},\qquad
\mathcal N \quad\text{(nonces)},\qquad
\mathcal M \quad\text{(messages)},\qquad
\mathcal T \quad\text{(tags)}.
\]

### Syntax

- \(\mathrm{KGen}()\to K\): a probabilistic key-generation algorithm that outputs a key \(K\in\mathcal K\). (Equivalently, \(K\leftarrow \mathrm{KGen}()\).)
- \(\mathrm{Tag}(K,N,M)\to T\): a tagging algorithm that takes a key \(K\in\mathcal K\), a nonce \(N\in\mathcal N\), and a message \(M\in\mathcal M\), and outputs a tag \(T\in\mathcal T\). In the usual deterministic formulation,
  \[
  \mathrm{Tag}:\mathcal K\times\mathcal N\times\mathcal M\to\mathcal T.
  \]
  If \(\mathrm{Tag}\) is randomized, its randomness is taken internally and the correctness statement below is understood to hold with probability \(1\) over that randomness.
- \(\mathrm{Vfy}(K,N,M,T)\to b\): a verification algorithm that takes a key \(K\in\mathcal K\), a nonce \(N\in\mathcal N\), a message \(M\in\mathcal M\), and a candidate tag \(T\in\mathcal T\), and outputs a bit
  \[
  b\in\{0,1\},
  \]
  where \(b=1\) means “accept” and \(b=0\) means “reject.” Thus
  \[
  \mathrm{Vfy}:\mathcal K\times\mathcal N\times\mathcal M\times\mathcal T\to\{0,1\}.
  \]

### Correctness

The scheme is **correct** if honestly generated tags are always accepted. Formally, for every \(K\) in the support of \(\mathrm{KGen}()\), every nonce \(N\in\mathcal N\), and every message \(M\in\mathcal M\),
\[
\mathrm{Vfy}\bigl(K,N,M,\mathrm{Tag}(K,N,M)\bigr)=1.
\]
If \(\mathrm{Tag}\) is deterministic, this equality holds with probability \(1\). If \(\mathrm{Tag}\) is randomized, then the requirement is
\[
\Pr\!\left[\mathrm{Vfy}\bigl(K,N,M,\mathrm{Tag}(K,N,M)\bigr)=1\right]=1,
\]
where the probability is over the internal randomness of \(\mathrm{Tag}\), and equivalently over both \(\mathrm{KGen}\) and \(\mathrm{Tag}\) if \(K\) is also random.

The nonce \(N\) is an explicit input to both \(\mathrm{Tag}\) and \(\mathrm{Vfy}\). The scheme’s security typically additionally assumes that, under any fixed key, nonces are not reused by the tagging oracle, but this uniqueness condition is a security requirement on usage rather than part of the basic correctness definition.
