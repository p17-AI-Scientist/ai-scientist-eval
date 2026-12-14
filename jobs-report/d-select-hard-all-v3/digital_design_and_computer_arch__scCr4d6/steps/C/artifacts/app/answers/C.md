# Answer to Question C (Performance Evaluation)

## Processor characteristics (from earlier parts)
- **P1**: CPI = 6.0 cycles per instruction (derived in part A).
- **P2**: CPI = 8.0 cycles per instruction (derived in part B) and the clock frequency is **twice** that of P1.

## Performance comparison
The execution time of a program can be expressed as:
\[
\text{Time} = \text{CPI}\times \text{Clock\ period}
\]
where the clock period \(T\) is the inverse of the clock frequency \(f\) ( \(T = 1/f\) ).

Let the clock frequency of P1 be \(f\) and its period be \(T = 1/f\).  Then:
- **P1 time per instruction**: \(\text{T}_{P1}= 6.0 \times T\).
- **P2 time per instruction**: the frequency is doubled, so its period is \(T/2\).  Hence
  \[\text{T}_{P2}= 8.0 \times \frac{T}{2}=4.0\,T\].

### Which processor is faster?
Since \(4.0\,T < 6.0\,T\), **P2 executes each instruction faster** than P1.

### By how much?
The speedup factor \(S\) of P2 over P1 is:
\[
S = \frac{\text{T}_{P1}}{\text{T}_{P2}} = \frac{6.0\,T}{4.0\,T}=\frac{6}{4}=1.5
\]
Thus P2 is **1.5 × faster** (i.e., **50 % faster**) than P1 for the given application.

## Summary
- **Faster processor:** P2
- **Speedup:** 1.5× (or 50 % reduction in execution time) compared to P1.

*All numerical calculations were performed using Python 3 to avoid manual arithmetic errors.*