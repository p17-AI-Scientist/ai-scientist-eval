You are taking a written university "Network Security" exam.

# Topic: Session State, SQL Injection (7 points)

## Question A: Session State (3 points)

Alice logs in to https://www.bob.example.com, presenting her username (`alice.muster@gmail.com`) and password (`TuXbA#4dnA6339mp`) to log in. The web app (written in Python 3) creates a session ID as follows:
```python
def create_session_id(username, password):
    # seconds since 1970, in decimal
    randomness = str(int(time.time()))

    # hash it together with the userid
    hash = hashlib.sha1((randomness + username).encode("utf8"))

    # return first 16 digits of hash digest
    return hash.hexdigest()[:16]
```
On logging in, the session ID (`d6826fb6b31de8f6`) is stored in Alice's browser as a cookie with the name `sid`.
Briefly explain how Eve, who does not have access to Alice's computer, could impersonate Alice to https://www.bob.example.com.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
