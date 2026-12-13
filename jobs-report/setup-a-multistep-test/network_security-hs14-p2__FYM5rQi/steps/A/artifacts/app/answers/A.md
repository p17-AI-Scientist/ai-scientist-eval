# Availability (2 points)

## 1.  Model of the service  

A cloud service that runs on a single **server infrastructure** and is accessed through a single **network infrastructure** can be modelled as a **series system**:

```
Server  →  Network  →  Client
```

In a series system the whole service is **available only if every component is available** at the same instant.  
If the components are statistically independent, the end‑to‑end availability \(A_{\text{service}}\) is the product of the individual availabilities:

\[
A_{\text{service}} = A_{\text{server}} \times A_{\text{network}} .
\]

## 2.  Supplied availabilities  

* Server supplier: \(A_{\text{server}} = 99.99\% = 0.9999\).  
* Network supplier: \(A_{\text{network}} = 99.999\% = 0.99999\).

## 3.  End‑to‑end availability  

\[
\begin{aligned}
A_{\text{service}}
&= 0.9999 \times 0.99999 \\[2mm]
&= (1 - 10^{-4}) \times (1 - 10^{-5}) \\[2mm]
&= 1 - 10^{-4} - 10^{-5} + 10^{-9} \\[2mm]
&= 1 - 1.1\times10^{-4} + 10^{-9} \\[2mm]
&= 0.999891 \; (\text{approximately}) .
\end{aligned}
\]

Expressed as a percentage:

\[
A_{\text{service}} \approx 99.9891\% .
\]

## 4.  Comparison with the desired SLA  

The target SLA is **99.99 %**.  
The calculated end‑to‑end availability (99.9891 %) is **0.0009 % lower** than the target:

\[
99.9891\% < 99.99\% .
\]

Thus the service, as built from the supplied components, **does not meet** the promised 99.99 % availability.

## 5.  What would be required to meet the SLA?  

To offer a 99.99 % SLA you must raise the end‑to‑end availability to at least 0.9999.  
Because in a series system the overall availability is limited by the weakest link, you would need to:

* **Add redundancy** (e.g., two independent servers or two independent network paths) so that the effective availability becomes:

\[
A_{\text{redundant}} = 1 - (1-A_1)(1-A_2) \ge 0.9999,
\]

  where \(A_1, A_2\) are the availabilities of the parallel components.

* Or **obtain a higher‑guaranteed availability** from one (or both) suppliers, such that:

\[
A_{\text{server}} \times A_{\text{network}} \ge 0.9999 .
\]

  For example, keeping the network at 99.999 % and raising the server guarantee to at least

\[
\frac{0.9999}{0.99999}=0.99991\;(99.991\%).
\]

## 6.  Conclusion  

Given the supplied figures (99.99 % server, 99.999 % network) and assuming independent operation, the combined availability of the cloud service is **99.9891 %**, which is **below** the desired 99.99 % SLA. Therefore you **cannot** legitimately offer your clients a 99.99 % availability SLA unless you introduce additional redundancy or obtain higher‑availability guarantees from your suppliers.
