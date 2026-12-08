Let \(\sigma_0=\sigma_{zero}[x\mapsto 1]\). Then \(\sigma_0(x)=1\) and \(\sigma_0(y)=0\).

- The outer `while y = 0` is entered because \(y=0\), using \(\text{WhT}_{NS}\).
- The inner `while x > 0` is entered because \(x=1>0\), using \(\text{WhT}_{NS}\).
- Executing the body once gives \(x=x-2\) and \(y=y+3\), so after the body \(x\not>0\) and \(y=3\).
- Thus the inner while terminates via \(\text{WhF}_{NS}\) once.
- Returning to the outer while, \(y=3\), so \(y=0\) is false, and the outer while terminates via \(\text{WhF}_{NS}\) once more.

Therefore \(\text{WhF}_{NS}\) is applied exactly twice.

\[
\boxed{2}
\]
