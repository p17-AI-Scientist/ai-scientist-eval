We need to output the content of file A.md with answer. Provide sketch proof: reduction from MAC forgery to PRF distinguishing. Show that if attacker forges a new tag on new message with non-negligible advantage ε_MAC, we can construct PRF distinguisher B that uses A as subroutine: B gets oracle either PRF with random key or random function; B forwards queries to A; when A outputs (M*, T*), B checks if T* equals oracle output on M*; if yes, output 1 else 0. Compute advantage differences. Need bound: ε_MAC ≤ ε_PRF + 1/|T| (collision probability). Since MAC does not have verification oracle, strong unforgeability: can't produce new tag for any message, even same message with new tag. Because Tag is deterministic PRF, any second tag would match same output, so only chance is random guess.

Provide rigorous steps, define games: G0 real MAC, G1 replace PRF with random function, G2 trivial game where forging probability is only chance of guessing correct tag for new message: 1/|T|. Show reductions.

Write answer in markdown.

Let's craft.