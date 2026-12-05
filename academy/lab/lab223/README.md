# lab223: Ansible CloudCart playbooks (five faults)

A teammate wrote five small CloudCart playbooks in a hurry. Each has one fault. Fix them all and score 5 of 5.

Needs: ansible-core (any recent version) and bash. Nothing else: the playbooks run on your own machine (`localhost`, local connection), so there are no servers to set up and nothing to pay for.

Steps
1. Copy the folder to an empty place. Run `./check.sh`. Your start score is 0 of 5. Each FAIL line tells you the goal, not the fix.
2. Run a playbook by hand to see its real error: `ansible-playbook p1_yaml.yml`. The message names the file, the line and the task.
3. Fix one fault at a time. After each change run `./check.sh`.
4. When you reach 5 of 5, save the output. That is your result.
5. Run `./clean.sh`. It removes the `out` folder and prints CLEAN. Save that too.

Hints
- p1: the arguments of a task must be indented under the module name.
- p2: compare the variable name in the error with the name in `vars`.
- p3: a module name has a typo. `ansible-doc -l | grep copy` lists the real names.
- p4: `command` and `shell` always say changed. Use modules that describe a state (`file`, `lineinfile`).
- p5: the notify text must match the handler name exactly.

Mastery evidence: your 5 of 5 output, a short note of what you fixed and how you found each fault, and the CLEAN output.
Solutions are in the `solutions` folder. Try first.
