**Answer: Probability that an alarm is false**

Let  

* \(N = 10^{7}\) – total number of flows observed per day.  
* \(p_{\text{mal}} = 10^{-6}\) – probability that a given flow is malicious.  
* \(p_{\text{fp}} = 10^{-5}\) – probability that a *legitimate* flow raises an alarm (false positive).  
* The IDS is perfect on malicious traffic, i.e. every malicious flow raises an alarm (true‑positive rate = 1).

---

### 1. Expected numbers of alarms  

**Malicious (true) alarms**  

\[
E[T] = N\;p_{\text{mal}} = 10^{7}\times10^{-6}=10 .
\]

**False alarms**  

The number of legitimate flows is \(N-E[T]\approx N\) (the subtraction of 10 is negligible for the expectation).  
Hence  

\[
E[F] = (N-E[T])\,p_{\text{fp}}
      \approx N\,p_{\text{fp}}
      = 10^{7}\times10^{-5}=100 .
\]

**Total alarms**  

\[
E[A]=E[T]+E[F]=10+100=110 .
\]

---

### 2. Probability that a randomly observed alarm is false  

The alarm‑level false‑positive probability is the proportion of false alarms among all alarms:

\[
\boxed{\;P(\text{alarm is false}) = \frac{E[F]}{E[A]} = \frac{100}{110}= \frac{10}{11}\approx 0.91\;(91\%)\; } .
\]

Because the expectations are based on very large numbers of independent flows, the ratio of expectations is an accurate estimate of the actual probability. Thus, roughly nine out of ten alarms produced by this IDS would be false alarms.
