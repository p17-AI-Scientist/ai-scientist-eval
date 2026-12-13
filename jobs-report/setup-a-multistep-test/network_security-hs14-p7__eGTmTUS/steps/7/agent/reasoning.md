We need to produce JSON mapping each label i-vi to choice. Determine correct type.

i) Exploits Unix utilities to get shell, then finds other computers and attempts remote shell to infect: that's a worm (self-propagating). Could also be a worm. So Worm.

ii) Encrypts documents, demands payment, deletes key if not paid: Ransomware.

iii) Gaming client that mines cryptocurrency when not used: that's a Trojan (malicious software disguised as legitimate). Could be called a Trojan (or maybe a unwanted program). So Trojan.

iv) File-sharing installer includes component that redirects mistyped URL to its own search page. That's like a browser hijacker, maybe Trojan again. It's installed as part of legitimate software, malicious redirect. Could be Trojan. Not worm. So Trojan.

v) Copy-protection program intercepts CD access, hides processes/files, uses admin privileges: that's Rootkit (stealth, intercepts system calls). So Rootkit.

vi) Smartphone app uses accelerometer to infer keystrokes on laptop: That's a keylogger (captures keystrokes). Though remote side, but it's essentially keylogging. So Keylogger.

Thus map: i: Worm, ii: Ransomware, iii: Trojan, iv: Trojan, v: Rootkit, vi: Keylogger.

Create JSON.

