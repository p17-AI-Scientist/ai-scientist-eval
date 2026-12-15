You are taking a written university "Network Security" exam.

# Topic: Malware (6 points)

## Question 7 (6 points)

For each of the following six examples of malware, choose the type that it is closest to out of the following: trojan, worm, rootkit, keylogger, or ransomware. Some types may be answered more than once, and some not at all. Each correct answer gives 1 point.

### Items

i) The program exploits vulnerabilities in Unix utilities to get a shell, then finds other computers connected to the infected machine and attempts to get a remote shell on the other machines to infect them as well.
ii) The program encrypts the user's documents and photos, and only releases the decryption key when the user pays a fee. If the user does not pay within 24 hours, it permanently deletes the decryption key.
iii) A gaming company allows users to play online games against each other by downloading a free gaming client to their machines. However, when the user is not playing a game, the client software mines for Bitcoin and sends the results to the company.
iv) A file-sharing program's installer requires the installation of several components. Among the required components is a program that redirects any mistyped URL to its own search page with results.
v) A copy-protection program for an audio CD intercepts all accesses to the CD drive of the machine, only allowing access through the software's own music player. The program also exploits administrative privileges to stop system tools from displaying processes or files whose names begin with `$sys$`.
vi) A smartphone with a malware app lies on a table next to a laptop. The app uses the smartphone's accelerometer to determine what the user typed on the laptop.

## How to submit

For each item, choose one of: Trojan, Worm, Rootkit, Keylogger, Ransomware. A correct answer gives 1 point, a wrong one 0 points, and a blank one 0 points.

Write your answers to `/app/answers/7.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
