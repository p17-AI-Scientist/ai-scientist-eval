We need to write answer to Question D: Define syntax and correctness of a nonce-based MAC scheme in terms of its constituent algorithms (KGen, Tag, Vfy). Provide rigorous reasoning as exam answer. Use markdown. Should include definitions: key generation outputs key, Tag takes key, message, and nonce (or maybe includes nonce as part of tag). Typically nonce-based MAC: Tag(K, M, N) produces tag t where N is a nonce that must be unique per message (or per key). Vfy(K, M, N, t) outputs accept/reject, and correctness: for any K from KGen, any nonce N not previously used (or any N?) and any message M, Vfy(K, M, N, Tag(K,M,N)) = accept. Also define uniqueness requirement: adversary can't reuse nonce. Could define that the scheme is deterministic given K, N, M; Tag must be deterministic. Provide syntax: three PPT algorithms:

- KGen(1^λ) → K
- Tag(K, M, N) → τ (or σ)
- Vfy(K, M, N, τ) → {0,1}

Correctness: For all λ, for all K ← KGen(1^λ), for all M ∈ X, for all N ∈ N (nonce space), Vfy(K, M, N, Tag(K,M,N)) = 1.

Optionally define domain of nonces: N must be unique per key; maybe defined as a set of allowed nonces; maybe the scheme must have a property that overflows cause reject.

Thus answer: Provide syntax description and correctness equation.

Will also mention that Tag algorithm may like incorporate nonce as an input to PRF: τ = F(K, (N || M)). Or uses a random nonce as part of output.

Thus answer in markdown. Provide formal definitions.

Let's produce /app/answers/D.md content.