**Answer – Question G**

The state  

\[
\sigma_{zero}[x \mapsto -1][y \mapsto 3]\;\;(\text{denoted }S_{-1,3})
\]

appears **8** times in the derivation tree.

---

### 1.  Execution trace

| step | statement executed | starting state | resulting state |
|------|-------------------|----------------|-----------------|
| 0 | initial       | \(S_0 =\sigma_{zero}[x\mapsto 1]\) | – |
| 1 | `x := x‑2`     | \(S_0\) | \(S_1 =\sigma_{zero}[x\mapsto -1]\) |
| 2 | `y := y+3`     | \(S_1\) | \(S_{-1,3}\) |
| 3 | inner `while x>0 do … end` (first test true) | \(S_0\) | \(S_{-1,3}\) |
| 4 | inner `while x>0 …` (second test false) | \(S_{-1,3}\) | \(S_{-1,3}\) |
| 5 | outer `while y=0 do … end` (first test true) | \(S_0\) | \(S_{-1,3}\) |
| 6 | outer `while y=0 …` (second test false) | \(S_{-1,3}\) | \(S_{-1,3}\) |

Thus the only state other than the initial one that ever occurs is \(S_{-1,3}\).

---

### 2.  Where \(S_{-1,3}\) occurs in the derivation tree

The natural‑semantics derivation consists of the following judgments (each written as  
\(\langle\text{statement},\;\sigma\rangle \longrightarrow \sigma'\)):

| node (rule) | judgment | role of \(S_{-1,3}\) |
|-------------|----------|----------------------|
| **Ass\(_{NS}\)** for `y := y+3` | \(\langle y:=y+3,\;S_1\rangle \longrightarrow S_{-1,3}\) | **right‑hand side** (1) |
| **Seq\(_{NS}\)** for the body `x := … ; y := …` | \(\langle x:=x-2;\;y:=y+3,\;S_0\rangle \longrightarrow S_{-1,3}\) | **right‑hand side** (2) |
| **WhF\(_{NS}\)** for the **inner** while (second test) | \(\langle\text{while }x>0\text{ do }…\text{ end},\;S_{-1,3}\rangle \longrightarrow S_{-1,3}\) | **left‑hand side** (3) and **right‑hand side** (4) |
| **WhF\(_{NS}\)** for the **outer** while (second test) | \(\langle\text{while }y=0\text{ do }…\text{ end},\;S_{-1,3}\rangle \longrightarrow S_{-1,3}\) | **left‑hand side** (5) and **right‑hand side** (6) |
| **WhT\(_{NS}\)** for the **inner** while (first test) | \(\langle\text{while }x>0\text{ do }…\text{ end},\;S_0\rangle \longrightarrow S_{-1,3}\) | **right‑hand side** (7) |
| **WhT\(_{NS}\)** for the **outer** while (first test) | \(\langle\text{while }y=0\text{ do }…\text{ end},\;S_0\rangle \longrightarrow S_{-1,3}\) | **right‑hand side** (8) |

Counting each occurrence listed above gives:

\[
1 + 1 + 2 + 2 + 1 + 1 = 8
\]

---

### 3.  Conclusion

The state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\) appears **eight (8) times** in the natural‑semantics derivation tree (counting both left‑hand and right‑hand occurrences).
