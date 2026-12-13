# Answer E

**Number of appearances of the state \(\sigma_{zero}[x \mapsto 1]\): 5**

---

### Reasoning

We construct the big‑step (natural‑semantics) derivation tree for the program

```
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```

starting from the initial state
\(\sigma_{0}=\sigma_{zero}[x \mapsto 1]\) (hence \(\sigma_{0}(x)=1\) and \(\sigma_{0}(y)=0\)).
Every time this state occurs on the *left* or on the *right* side of a transition we count one appearance.

Below we list all the transitions that involve \(\sigma_{0}\).

1. **Root of the tree – outer `while`**
   \(\langle\text{while } y=0\text{ do } s\, , \sigma_{0}\rangle \to \sigma_{final}\)
   – the state \(\sigma_{0}\) appears on the left of the rule \(\text{WhT}_{NS}\) (the outer loop’s condition is true).  **(1st appearance)**

2. **Premise of the outer `while` – inner `while`**
   The body of the outer loop is the inner loop, so the first premise of the outer \(\text{WhT}\) is
   \(\langle\text{while } x>0\text{ do } s_{inner}\, , \sigma_{0}\rangle \to \sigma_{1}\).
   The same state \(\sigma_{0}\) occurs again on the left. **(2nd appearance)**

3. **Premise of the inner `while` – the sequence**
   Because the inner condition is true, we apply \(\text{WhT}_{NS}\) and must evaluate the body
   \(\langle x:=x-2;\; y:=y+3 , \sigma_{0}\rangle \to \sigma_{2}\).
   Here \(\sigma_{0}\) is the left‑hand state of that transition. **(3rd appearance)**

4. **First premise of the sequence rule**
   The body is a sequential composition, so we use \(\text{Seq}_{NS}\):
   \(\langle x:=x-2 , \sigma_{0}\rangle \to \sigma_{a}\).
   Again \(\sigma_{0}\) appears on the left. **(4th appearance)**

5. **Conclusion of the sequence rule**
   The result of the two assignments is expressed by the conclusion of \(\text{Seq}_{NS}\):
   \(\langle x:=x-2;\; y:=y+3 , \sigma_{0}\rangle \to \sigma_{2}\).
   The same state \(\sigma_{0}\) is present on the left of this conclusion. **(5th appearance)**

No other rule in the derivation mentions the initial state; after the first execution of the inner loop the state has changed (\(x\) becomes \(-1\) and \(y\) becomes \(3\)), so subsequent premises involve a different state.

Hence the state \(\sigma_{zero}[x \mapsto 1]\) occurs **exactly five times** in the natural‑semantics derivation tree.
