**Answer – Question B.2**

The IDS observes \(10^{7}\) flows per day.  
A flow is either **malicious** (probability \(10^{-6}\)) or **legitimate** (probability \(1-10^{-6}\)).  

1. **Expected number of legitimate flows**

\[
\begin{aligned}
E[\text{legitimate flows}]
&= 10^{7}\times\bigl(1-10^{-6}\bigr)\\
&= 10^{7} - 10^{7}\times10^{-6}\\
&= 10^{7} - 10 \\
&\approx 9\,999\,990 .
\end{aligned}
\]

2. **Probability that a legitimate flow raises an alarm**

Given in the statement: \(P(\text{alarm}\mid\text{legitimate}) = 10^{-5}\).

3. **Expected number of false alarms**

A false alarm occurs when a *legitimate* flow triggers an alarm. Hence

\[
\begin{aligned}
E[\text{false alarms}]
&= E[\text{legitimate flows}] \times P(\text{alarm}\mid\text{legitimate})\\[4pt]
&\approx (10^{7} - 10)\times 10^{-5}\\[4pt]
&= 10^{7}\times10^{-5} - 10\times10^{-5}\\[4pt]
&= 100 - 0.0001\\[4pt]
&\approx 99.9999 \;\approx\; 100 .
\end{aligned}
\]

\[
\boxed{\text{About }100\text{ false alarms are generated per day (on average).}}
\]
