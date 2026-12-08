We need answer B.4 only. Need craft markdown. We need explain bypass equals sign check. SQL injection without '='. Need examples. Common boolean tautology using OR with truthy condition not requiring =, e.g. `' OR 1 --`? Let's analyze context: web service checks for equals sign in input, so `' OR '1' = '1` and `' OR 'a' = 'a` detected. How defeat? Use SQL operators not requiring equals: `' OR 1 --` or `' OR '1' LIKE '1`? LIKE uses no equals. Or use `OR 1` directly. Need account query likely `WHERE username = '$username' AND password = '$password';` Input username: `' OR 1 --` yields `WHERE username = '' OR 1 --' AND password = '...';` Since OR 1 is truthy. Contains no `=`. Or use `' OR 'x' LIKE 'x`? But string context and quote. Need ensure syntactic. If input `' OR 1 -- ` then query:

SELECT * FROM users WHERE username = '' OR 1 --' AND password = '...';

The `--` comments out rest. `OR 1` is true. No equals sign in payload. Good. But if spaces filtered? no.

Also use inequality operators `<`, `>`, `LIKE`, `IN`, `BETWEEN`, `IS NOT NULL`, `EXISTS`. Example `' OR 1 LIKE 1 --` maybe. `' OR 'a' LIKE 'a` no equals. Or `' OR '1' LIKE '1`. But need comment to remove trailing quote. `' OR 1 --` simplest.

Need mention check for equals only catches `=` character, not other comparison operators or truthy constants. Defeated by tautology that doesn't use `=`, e.g. `' OR 1 --` or `' OR 'a' LIKE 'a` or `' OR 1 BETWEEN 0 AND 2 --`, or `' OR username IS NOT NULL --`. Also can use `LIKE`, `IN`, `<`, `>`, `!=`? `!=` has equals. `<>` no equals. `' OR 1 <> 0 --` no equals? Contains `<` `>` no equals. `OR 1` sufficient.

Need answer in markdown. Since instructions: reply exact content answer file. We should only output markdown. Good.

Need rigorous reasoning. Include unsafe query. Check for `=` character. Payload no equals. Explain SQL parser. Include maybe if input must be username and password. Could also use password field. Example username `' OR 1 -- `.

Need be careful with SQL comment syntax: In MySQL `-- ` requires space after. In SQL standard `--` to end line; in MySQL needs whitespace. We can use `#` for MySQL or `/*`. Use `-- ` with trailing space. Payload `' OR 1 -- ` (with trailing space). Query becomes `... username = '' OR 1 -- ' AND password = '...';` The `-- ` comments out rest. Good. If web input trimming? not specified. Use `/*` comment: `' OR 1 /*`? Need comment closing? MySQL `/*` must close. Use `-- `. Or `#` for MySQL. Could use `' OR 1 OR ''='` contains equals no. Use `' OR 1 -- ` okay.

Need mention `OR 1` is always true because nonzero integer is truthy. If DB requires boolean, `OR 1` works in MySQL. Could use `OR TRUE` no equals. `TRUE` keyword. Payload `' OR TRUE -- ` no equals. This is even cleaner. Query: `username = '' OR TRUE -- ...` true. No equals in input. But the app check for equals in input only; `TRUE` no equals. Good.

Could also use `' OR 'a' LIKE 'a` but then need close string and comment. Let's write.

Need answer B.4. Final exact content.