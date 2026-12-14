**File:** `/app/answers/B.md`  

---  

# Problem 1 – B  
### Extending the PRF‑based MAC to a larger message domain  

Let  

* \(F : \{0,1\}^{k}\times \mathcal{X}\rightarrow\mathcal{T}\) be the PRF used in part (a).  
* \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a deterministic hash (compression) function.  

We build a MAC for messages in the larger set \(\mathcal{X}'\) by **hash‑then‑PRF**:

\[
\begin{aligned}
\text{KeyGen}()                &\;\to\;K\in\{0,1\}^{k},\\[1mm]
\text{Tag}(K, M')              &\;=\;F\bigl(K,\; H(M')\bigr), \qquad M'\in\mathcal{X}',\\[1mm]
\text{Verify}(K, M', T)        &\;=\;[\, T = F\bigl(K,\; H(M')\bigr)\,].
\end{aligned}
\]

---

## Required property of \(H\)

For the resulting MAC to be **strongly unforgeable** we need that an adversary cannot produce two distinct messages \(M_1',M_2'\in\mathcal{X}'\) with the same hash value, because such a collision would turn a valid tag on one message into a valid tag on the other without touching the PRF.  

Hence we require

\[
\boxed{\text{\(H\) is *collision‑resistant*: it is computationally infeasible to find } 
      M_1'\neq M_2' \text{ such that } H(M_1') = H(M_2').}
\]

Collision resistance guarantees that any successful strong forgery for the composed scheme would either (i) break the underlying PRF‑based MAC on \(\mathcal{X}\) (which is strongly unforgeable by part (a)), or (ii) find a collision in \(H\), contradicting the assumption. Therefore the combined construction inherits strong unforgeability.
