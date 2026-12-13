# B.1 Expected number of malicious flows per day

The IDS observes  

\[
N = 10^{7}\;\text{flows/day}.
\]

Each flow is malicious with probability  

\[
p_{\text{mal}} = 10^{-6}.
\]

For a sequence of independent Bernoulli trials (each flow being “malicious” or “legitimate”), the expected number of successes (malicious flows) is the product of the number of trials and the success probability:

\[
\mathbb{E}[M] = N \times p_{\text{mal}} 
               = 10^{7} \times 10^{-6}
               = 10.
\]

\[
\boxed{\text{On average, there are } 10 \text{ malicious flows per day}.}
\]
