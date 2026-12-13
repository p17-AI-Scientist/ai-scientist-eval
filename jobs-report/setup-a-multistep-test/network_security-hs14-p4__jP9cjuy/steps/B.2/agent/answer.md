# B.2 Expected number of false alarms per day

### 1.  Determine the number of legitimate flows  

From part B.1 the expected number of malicious flows per day is  

\[
\mathbb{E}[M]=10.
\]

The total number of observed flows each day is  

\[
N = 10^{7}.
\]

Hence the expected number of **legitimate** (non‑malicious) flows is  

\[
\mathbb{E}[L]=N-\mathbb{E}[M]
            =10^{7}-10
            =9\,999\,990 .
\]

### 2.  Apply the false‑positive probability  

A legitimate flow raises an alarm with probability  

\[
p_{\text{FP}} = 10^{-5}.
\]

For independent Bernoulli trials, the expected number of false alarms is the product of the number of legitimate trials and the false‑positive probability:

\[
\mathbb{E}[\text{False Alarms}]
    = \mathbb{E}[L] \times p_{\text{FP}}
    = 9\,999\,990 \times 10^{-5}
    = 99.9999 .
\]

### 3.  Result  

Rounding to the nearest whole event (since an alarm count must be an integer):

\[
\boxed{\text{Approximately } 100 \text{ false alarms are generated per day on average}.}
\]
