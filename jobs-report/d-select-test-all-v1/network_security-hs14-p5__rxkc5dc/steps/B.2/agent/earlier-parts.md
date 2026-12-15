# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question B: SQL Injection

## Question B.1 (1 point)

Does SQL injection exploit a vulnerability in the web application code (custom code) or in the web server/database (eg. Apache/MySQL)? Explain your answer.

## How to submit

Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server/database (e.g., Apache/MySQL). This is because SQL injection occurs when user input is incorrectly filtered for string literal escape characters and thus not properly escaped. The vulnerability lies in the web application code's failure to properly escape and validate user input before using it in database queries. Therefore, the responsibility for preventing SQL injection lies with the developers of the web application, who must ensure that user input is properly sanitized and validated.
