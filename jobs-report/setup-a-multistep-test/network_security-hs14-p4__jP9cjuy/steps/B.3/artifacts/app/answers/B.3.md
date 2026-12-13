# B.3 Expected total number of alarms per day

### 1.  Alarms from malicious flows (true positives)

From part B.1 the expected number of malicious flows per day is  

\[
\mathbb{E}[M]=10 .
\]

The problem states that **every** malicious flow raises an alarm (probability = 1).  
Hence the expected number of true‑positive alarms is  

\[
\mathbb{E}[A_{\text{TP}}]=\mathbb{E}[M]\times 1 = 10 .
\]

### 2.  Alarms from legitimate flows (false positives)

From part B.2 we already computed the expected number of false alarms:  

\[
\mathbb{E}[A_{\text{FP}}]\approx 100 .
\]

### 3.  Total alarms

The total number of alarms is the sum of true‑positive and false‑positive alarms, because the two sets are disjoint (a flow cannot be both malicious and legitimate).

\[
\begin{aligned}
\mathbb{E}[A_{\text{total}}]
&= \mathbb{E}[A_{\text{TP}}] + \mathbb{E}[A_{\text{FP}}] \\
&= 10 + 100 \\
&\approx 110 .
\end{aligned}
\]

\[
\boxed{\text{On average, about } 110 \text{ alarms are generated per day}.}
\]
