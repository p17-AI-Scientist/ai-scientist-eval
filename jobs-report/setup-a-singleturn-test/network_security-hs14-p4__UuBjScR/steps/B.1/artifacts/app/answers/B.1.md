**Answer to Question B.1**

The IDS observes  

\[
N = 10^{7}\ \text{flows per day}.
\]

For each individual flow let  

\[
P(\text{malicious}) = 10^{-6}.
\]

The expected (average) number of malicious flows per day is the product of the total number of trials (flows) and the probability of success (a flow being malicious), because the number of malicious flows follows a binomial distribution \(X \sim \text{Binomial}(N, p)\) with \(p = 10^{-6}\).  

The mean of a binomial random variable is

\[
\mathbb{E}[X] = N p.
\]

Thus

\[
\mathbb{E}[X] = 10^{7} \times 10^{-6}
               = 10^{1}
               = 10.
\]

\[
\boxed{\text{On average, there are }10\text{ malicious flows per day}.}
\]
