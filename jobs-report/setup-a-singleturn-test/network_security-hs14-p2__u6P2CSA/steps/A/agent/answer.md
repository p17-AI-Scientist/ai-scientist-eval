**Answer – `/app/answers/A.md`**

---  

## Availability of the composite service  

The overall availability of a service that depends on several *independent* components is the product of the availabilities of the individual components.  
If  

* \(A_{\text{srv}} = 99.99\% = 0.9999\)  (server‑infrastructure)  
* \(A_{\text{net}} = 99.999\% = 0.99999\) (network‑infrastructure)  

then the availability of the **combined** platform is  

\[
\begin{aligned}
A_{\text{total}} &= A_{\text{srv}} \times A_{\text{net}} \\[4pt]
&= 0.9999 \times 0.99999 \\[4pt]
&= 0.999890001 \\
&= 99.9890001\%.
\end{aligned}
\]

Thus the maximum achievable availability, assuming no additional redundancy, is **99.989 %**, which is **slightly below** the desired 99.99 % level.

---

## Can we offer a 99.99 % SLA?  

**No.**  

* The contractual SLA must not promise a higher availability than can be guaranteed by the underlying infrastructure.  
* Because the product of the two supplied availabilities yields 99.989 %, there exists a non‑zero probability (≈ 0.001 % per year) that the service will be unavailable longer than a 99.99 % SLA permits.  
* Offering a 99.99 % SLA would therefore be **misleading** and could expose the provider to breach penalties.

---

## What would be required to reach 99.99 %?  

To raise the overall availability to at least 99.99 % the provider would need to introduce **additional redundancy** or **higher‑availability components**, for example:

| Option | Effect on overall availability |
|--------|--------------------------------|
| Deploy **N+1** or **active‑active** server clusters (e.g., two servers each 99.99 % → combined > 99.9999 %). |
| Use a network path with **multiple independent providers** (e.g., two 99.999 % links in parallel → combined ≈ 99.999999 %). |
| Implement **automatic fail‑over** and **health‑checking** mechanisms that mask single‑point failures. |

With such measures the combined availability can be pushed above the 99.99 % threshold, making the SLA defensible.

---

## Conclusion  

Given only the supplier guarantees of 99.99 % (servers) and 99.999 % (network), the best attainable availability for the cloud service is **99.989 %**. Consequently, a **99.99 % SLA cannot be legally or technically justified** without adding further redundancy or higher‑availability elements.
