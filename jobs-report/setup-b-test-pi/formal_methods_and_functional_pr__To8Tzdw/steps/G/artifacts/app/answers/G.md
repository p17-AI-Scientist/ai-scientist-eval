# Answer G

**Program**
```text
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

**Final state** after the whole execution is
\[\sigma_{2}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\]

### Where does \(\sigma_{2}\) appear in the derivation tree?
Recall the big‑step rules used:
- `while` true branch (\(\text{WhT}_{NS}\))
- `while` false branch (\(\text{WhF}_{NS}\))
- sequence (\(\text{Seq}_{NS}\))
- assignments (\(\text{Ass}_{NS}\))

The full derivation (omitting the obvious arithmetic evaluations) can be sketched as:

1. **Outer while (first iteration)** – \(\text{WhT}_{NS}\)
   \[\langle \text{while } y=0 \;\text{do}\; s_{inner}\;\text{end},\; \sigma_{0}\rangle \to \sigma_{2}\]
   - Premise A: \(\langle s_{inner}, \sigma_{0}\rangle \to \sigma_{2}\)
   - Premise B: \(\langle \text{while } y=0 \;\text{do}\; s_{inner}\;\text{end}, \sigma_{2}\rangle \to \sigma_{2}\) (the second premise is an application of \(\text{WhF}_{NS}\) because the guard is now false).

2. **Inner while (first iteration)** – \(\text{WhT}_{NS}\)
   \[\langle \text{while } x>0 \;\text{do}\; s_{seq}\;\text{end}, \sigma_{0}\rangle \to \sigma_{2}\]
   - Premise C: \(\langle s_{seq}, \sigma_{0}\rangle \to \sigma_{2}\)
   - Premise D: \(\langle \text{while } x>0 \;\text{do}\; s_{seq}\;\text{end}, \sigma_{2}\rangle \to \sigma_{2}\) (this is \(\text{WhF}_{NS}\) because the guard becomes false).

3. **Sequence of the inner loop body** – \(\text{Seq}_{NS}\)
   \[\langle x := x-2 ; y := y+3 , \sigma_{0}\rangle \to \sigma_{2}\]
   - Premise E: \(\langle x := x-2 , \sigma_{0}\rangle \to \sigma_{1}\) (\(\sigma_{1}=\sigma_{zero}[x\mapsto -1]\))
   - Premise F: \(\langle y := y+3 , \sigma_{1}\rangle \to \sigma_{2}\)

4. **Assignments** – each uses \(\text{Ass}_{NS}\)
   - \(\langle x := x-2 , \sigma_{0}\rangle \to \sigma_{1}\)
   - \(\langle y := y+3 , \sigma_{1}\rangle \to \sigma_{2}\)

### Counting the occurrences of \(\sigma_{2}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\)
We look at every transition (big‑step step) and note whether \(\sigma_{2}\) is the left‑hand or right‑hand state.

| Transition (rule) | Left state | Right state | Does \(\sigma_{2}\) appear? |
|-------------------|------------|------------|----------------------------|
| Outer WhT (root)  | \(\sigma_{0}\) | \(\sigma_{2}\) | **right** (1) |
| Inner WhT          | \(\sigma_{0}\) | \(\sigma_{2}\) | **right** (2) |
| Sequence           | \(\sigma_{0}\) | \(\sigma_{2}\) | **right** (3) |
| Assignment y       | \(\sigma_{1}\) | \(\sigma_{2}\) | **right** (4) |
| Inner WhF          | \(\sigma_{2}\) | \(\sigma_{2}\) | **left** (5) and **right** (6) |
| Outer WhF          | \(\sigma_{2}\) | \(\sigma_{2}\) | **left** (7) and **right** (8) |

No other rule mentions \(\sigma_{2}\).

Adding them up we obtain **8** appearances:
- Right side in four different transitions (outer WhT, inner WhT, sequence, assignment y).
- Left side in the two `while‑false` applications (inner WhF, outer WhF).
- Right side again in those same two `while‑false` applications.

Therefore the state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\) occurs **8 times** in the complete derivation tree.

---
**Answer: 8**