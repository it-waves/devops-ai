# lab228: secrets and configuration (five faults)

A teammate prepared five small CloudCart secrets and configuration scripts in a hurry. Each has one fault. Fix them all and score 5 of 5.

Needs: bash, openssl and nginx (only for the config test; it never starts a server). All values are fake lab values, and nothing leaves your machine.

Steps
1. Copy the folder to an empty place. Run `./check.sh`. Your start score is 0 of 5. Each FAIL line tells you the goal, not the fix.
2. Look at one file at a time. Fix one fault, then run `./check.sh` again.
3. At 5 of 5, save the output. That is your result.
4. Run `./clean.sh`. It removes the `out` folder and prints CLEAN. Save that too.

Hints
- f1: a secret written in a script is a leaked secret. Read it from an environment variable.
- f2: `ls -l` shows the mode. Only the owner should read a secret file.
- f3: rotation adds the new secret first. Removing the old one comes after the apps switch.
- f4: `openssl x509 -in out/app.crt -noout -checkend 2592000` asks if it expires in 30 days.
- f5: `nginx -t -p . -c f5_nginx.conf` points at the line with the typo.

Mastery evidence: your 5 of 5 output, a short note of what you fixed and how you found each fault, and the CLEAN output.
Solutions are in the `solutions` folder. Try first.
