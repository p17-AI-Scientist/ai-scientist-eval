The user wants a markdown file with MIPS assembly for the fib function, with reasoning. We need to produce the content of /app/answers/1.md. Must include code and explanations.

We need to follow MIPS calling convention: argument n in $a0? They said $4 is argument, which corresponds to $a0. Result in $2 which is $v0. Use registers accordingly. Use temporary registers $t0-$t7 ($8-$15). Need to preserve callee-saved registers if used, but we may not need. Use stack if needed for saving $ra if recursion, but this is iterative, no recursion, we can just use $ra not needed to be saved because we don't call other functions. But still need to adhere. Provide assembly code with comments.

Will provide rigorous reasoning: explain initialization, loop condition, update, etc. Also show prologue/epilogue.

Let's craft answer.