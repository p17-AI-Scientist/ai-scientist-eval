We need answer B.3. Need explain defeat substring ' OR ' check. Need rigorous. Need consider SQL injection bypass with comments, alternate whitespace, case? The check looks for substring exactly space OR space? "' OR '" includes leading quote then space OR space. If checks occurrence of substring ' OR ' (space O R space) in input. Need defeat by avoiding exact substring while still SQL syntax. Options: use comments to replace spaces: `'/**/OR/**/'1'='1`? Check substring ' OR ' (space OR space). `/**/OR/**/` does not contain space before OR? It has `*` before O and `*` after R, so not " OR ". SQL comments can act as whitespace: `'/**/OR/**/'1'='1`. But need ensure syntax: SELECT ... WHERE username = ''/**/OR/**/'1'='1' AND... In MySQL, `/**/` comment can be whitespace. But also need close? Let's craft.

Input `'/**/OR/**/'1'='1` yields:
WHERE username = ''/**/OR/**/'1'='1' AND password...
In MySQL, `/**/` is comment, acts as whitespace? Actually in MySQL, comments can replace whitespace; `SELECT 1/**/OR/**/1` works? Need verify. SQL standard comments act as whitespace. So `'' OR '1'='1` with comments: `''/**/OR/**/'1'='1` yes. The literal input might be `'/**/OR/**/'1'='1`. It does not contain space-OR-space, so bypass. However note check says substring ' OR ' with spaces. Could also use tab/newline: `'\tOR\t'1'='1` but if check only literal space, tabs bypass if SQL treats whitespace. But if input is URL encoded, decode? The server checks decoded string. Use newline `%0aOR%0a`? If check for space only, newline works. But robust answer: use comments or alternative whitespace, plus case mixing? The check is substring ' OR ' case-sensitive? Maybe `' oR '` if SQL keywords case insensitive and check only uppercase. But given exact substring ' OR ', lowercase or mixed case bypasses. However if check case-insensitive? They didn't say. Need mention both: SQL keywords case-insensitive, so `' oR '` avoids exact substring if case-sensitive; if case-insensitive, use comments/whitespace. Also use other SQL operators: `||`? In some DBs `||` is OR (Oracle, PostgreSQL; MySQL with PIPES_AS_CONCAT maybe). Or use `UNION SELECT` etc. But question likely expects alternate whitespace/comments. Need provide exact payload.

Need be careful: the input `'/**/OR/**/'1'='1` in a vulnerable query with username. Let's write:
Original: `SELECT ... WHERE username='<input>' AND password='...'`
Input: `'/**/OR/**/'1'='1`
Result:
`SELECT ... WHERE username=''/**/OR/**/'1'='1' AND password='...'`
In MySQL, `/**/` is a comment and acts as whitespace. The condition is `username='' OR '1'='1' AND password=...`. Due precedence AND before OR, the OR part `'1'='1' AND password=...` depends on password, so may not bypass if password unknown? Wait original example `' OR '1' = '1` yields `username='' OR '1'='1' AND password='...'`. In SQL, AND has higher precedence than OR, so expression is `username='' OR ('1'='1' AND password='...')`. That doesn't necessarily bypass unless password matches. But many examples use `' OR '1'='1' --` to comment rest. The earlier B.2 example was simplified and may be flawed due precedence. Need maybe craft payload that comments out rest.

The question says input such as `' OR '1' = '1` would be caught. To defeat: use comment and comment out rest? Input: `'/**/OR/**/'1'='1'-- ` or `'/**/OR/**/1=1--`. Need include trailing comment to remove `' AND password=...`. Check substring ' OR '? `'/**/OR/**/1=1-- -` no space-OR-space. Result:
`username=''/**/OR/**/1=1-- ' AND password='...'`
In MySQL, `-- ` requires space after --. But the input contains `-- ` with trailing space. Check substring ' OR '? Does `/**/OR/**/` not. The final `-- ` contains space but not ' OR '. Good. Could use `#` comment in MySQL: `'/**/OR/**/1=1#`. Then result:
`username=''/**/OR/**/1=1#' AND password='...'`
Works in MySQL. But if not MySQL? Use `--` standard. Need generic.

But the check specifically for `' OR '` (OR with space on either side). Could use `'/**/OR/**/1=1-- -` maybe. Need avoid literal ' OR ' anywhere. Let's design payload: `'/**/OR/**/1=1-- -`. Contains substring? " OR " no. It has `/**/OR/**/`. Good. In SQL: `'/**/OR/**/1=1-- -' AND password...` The `-- -` comments rest? SQL standard comments: `--` followed by any? MySQL requires whitespace or control after `--`, so `-- -` okay (space after --). If input ends with `-- -` then rest commented. But if input is embedded inside quotes? Let's see original:
`WHERE username = ''/**/OR/**/1=1-- -' AND password = '...'`
The `-- -' AND...` comments until newline; if query one line, rest commented. Works. The resulting condition: `username='' OR 1=1` true. Good.

Alternatively use `'/**/OR/**/'1'='1` with no trailing comment? That doesn't bypass password due precedence. Better use trailing comment.

Need answer: server's blacklist is too simple. Attackers can use SQL comments as whitespace, alternative whitespace characters (tab, newline, carriage return) if check only literal spaces, mixed case since SQL keywords case-insensitive, concatenation or other operators, URL encoding, and so on. The defense is not robust because it checks syntax pattern, not semantics; use parameterized queries.

Need mention if the check is only for exact substring `' OR '`, a payload like `'/**/OR/**/1=1-- -` avoids it. Let's verify no `' OR '` substring: string begins `'/**/OR...` (after quote slash, no space). There is no space before OR. It contains `OR` but not with spaces. Good.

Need possibly discuss if server strips comments? Not stated. If check rejects only ' OR ' then bypass.

Let's formulate answer with rigorous reasoning. Also mention if check is case-sensitive, `' oR '` etc. If case-insensitive but only spaces, use comments/tabs. If it normalizes whitespace? But not in question. Need answer "Suppose web service checks for occurrence of substring ' OR ' ... How can defense be defeated?" So present one payload and explain.

Need ensure Markdown only. The final answer should be complete answer to B.3. Use LaTeX or code.

Let's include payload:
```
'/**/OR/**/1=1-- -
```
For MySQL. Or general:
```
'/**/OR/**/'1'='1'-- -
```
Need check: If input is `'/**/OR/**/'1'='1'-- -`, result:
`username=''/**/OR/**/'1'='1'-- -' AND password='...'`
The `-- -' AND...` comments out. Condition `username='' OR '1'='1'` true. It includes `'1'='1'` maybe no issue. It contains no ' OR '. Good. But does it have `' OR '`? No. Good.

Could also use `%09` tab: `'\tOR\t'1'='1` but if URL decoded and SQL treats tab as whitespace. Payload string `'\tOR\t1=1-- -`? Need avoid. But comments are more illustrative.

Need explain SQL comments act as whitespace / ignore rest. In SQL, `/**/` is a block comment that can separate tokens. The input no longer contains the exact substring `' OR '` because the spaces are replaced by comments. The database parser ignores the comments and sees an `OR` operator with a legitimate quote structure, so the injection still works. Also trailing `-- -` comments out the remainder of query, avoiding password check. If `--` needs a space, `-- -` has one. For MySQL, `#` works. For generic, `-- `.

Potential issue: If input is checked before URL decoding? Then `%27%2F%2A...` etc. But not needed.

Need perhaps mention that blacklist checks are in general insufficient: SQL is expressive and has many equivalent representations. But answer one point.

Let's craft final answer in markdown. Desired oververbosity 5. Include exact payload and resulting query. Maybe mention mixed case and alternate whitespace. Use rigorous reasoning.

Need ensure no mention of "only this file graded" etc. Final only answer.