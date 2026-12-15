**Answer: B.3 – Expected total number of alarms per day**

The IDS processes  

\[
N = 10^{7}\;\text{flows/day}.
\]

Each flow is malicious with probability  

\[
p_{\text{mal}} = 10^{-6},
\]

and legitimate (non‑malicious) with probability  

\[
p_{\text{leg}} = 1-p_{\text{mal}} \approx 1.
\]

---

### 1. Expected number of malicious flows  

\[
E[\text{malicious flows}] = N\;p_{\text{mal}} = 10^{7}\times10^{-6}=10.
\]

All malicious flows raise an alarm (probability = 1), so the expected number of **true‑positive alarms** is  

\[
A_{\text{TP}} = 10.
\]

---

### 2. Expected number of false alarms  

The expected number of legitimate flows is  

\[
E[\text{legitimate flows}] = N - E[\text{malicious flows}]
    = 10^{7} - 10 \approx 10^{7}.
\]

A legitimate flow raises an alarm with probability  

\[
p_{\text{FP}} = 10^{-5}.
\]

Hence the expected number of **false‑positive alarms** is  

\[
\begin{aligned}
A_{\text{FP}} &= (10^{7} - 10)\;p_{\text{FP}}  \\
              &= (10^{7} - 10)\times10^{-5}\\
              &= 10^{2} - 10\times10^{-5}\\
              &= 100 - 0.0001 \approx 100 .
\end{aligned}
\]

---

### 3. Expected total number of alarms  

\[
\begin{aligned}
A_{\text{total}} &= A_{\text{TP}} + A_{\text{FP}}\\
                 &= 10 + 100 - 0.0001\\
                 &\approx 110 \;\text{alarms per day}.
\end{aligned}
\]

**Therefore, on average the IDS will generate about 110 alarms per day.**
