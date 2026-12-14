We need to answer relationship between security of textbook RSA and integer factorisation. Explain that breaking RSA (recovering plaintext from ciphertext or computing private key) is at least as hard as factoring N; reduction: given a factoring algorithm, can compute φ(N) and then d from e, thus break RSA. Conversely, there is no known reduction from RSA to factoring; best known attacks are based on factoring or related problems (e.g., RSA problem). So security relies on hardness of RSA problem, which is believed to be equivalent to factoring under certain conditions. Provide reasoning, mention chosen ciphertext attacks, deterministic, not IND-CCA etc. But answer D.2 is 2 points, so concise but rigorous.

Write markdown, latex.

