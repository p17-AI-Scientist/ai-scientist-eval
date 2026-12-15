We need to answer question B.3: describe how to defeat a simplistic filter that blocks substring ' OR ' (with spaces). Need rigorous reasoning. Provide answer in markdown.

Explain that attacker can use different case, comment, parentheses, use different whitespace patterns, use alternative operators like ||, concatenate, use double dash, use Unicode whitespace, or use encoding, etc. Use alternative payload like `' or 1=1--` without spaces? Actually substring check is for " OR " with spaces. So attacker can supply `' OR   1=1`? It includes spaces but still ' OR ' present. Could use `' or 1=1` lower case; not matched due to case sensitivity. Also could use tab or newline as whitespace. Or use comment to terminate: `' OR 1=1/*`. Or use `'||'` which is same logical OR in some DBs. Or use `UNION SELECT` etc. Also use `%20` encoding. Also can use `/**/` comments to break up. So answer.

Provide rigorous reasoning: filter is a black-box string search, not parsing, so can be bypassed by alternative representations.

Let's craft answer.