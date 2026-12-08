# Question C

The rule \(\mathrm{Seq}_{NS}\) is applied **1 time**.

The only sequence statement in the program is the body of the inner loop:
\[
x:=x-2;\ y:=y+3.
\]
Therefore, the derivation of this sequence uses
\[
\frac{
\langle x:=x-2,\sigma_0\rangle \to \sigma'
\qquad
\langle y:=y+3,\sigma'\rangle \to \sigma''
}{
\langle x:=x-2;\ y:=y+3,\sigma_0\rangle \to \sigma''
}
\ (\mathrm{Seq}_{NS}).
\]
This accounts for one application of \(\mathrm{Seq}_{NS}\).

The outer loop body is just the inner loop, with no surrounding sequence, and there are no other semicolon-separated statements. Hence the derivation tree contains exactly

\[
\boxed{1}
\]

application of the rule \(\mathrm{Seq}_{NS}\).
