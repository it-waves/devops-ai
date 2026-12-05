# MC30 Ansible: plan (5 lessons, L219-L223; 8 objectives restructured per owner rule)

Environment: REAL ansible-core 2.22 run in the workspace, connecting over REAL SSH (key authentication) to two managed hosts (node1, node2: separate Linux users on separate sshd instances, ports 2201 and 2202). Terminal output on screen is real. Label: "REAL ANSIBLE · real SSH to managed hosts". Managed hosts are local sshd instances, not cloud VMs, and the lessons say so. Tomcat deployment (L222) uses the Tomcat already used in the Tomcat domain. Labs: VERIFIED only for what ran for real.

| Lesson | Objectives | Topic |
|---|---|---|
| L219 | MC30-O01, O02 | Control node, managed hosts, inventory (INI and YAML, groups, variables), SSH keys and connection; ad hoc commands and core modules (ping, command, shell, copy, file, package-style, setup facts) |
| L220 | MC30-O03 | Playbooks: variables, tasks, handlers, Jinja2 templates, check mode and diff |
| L221 | MC30-O04, O05 | Roles (ansible-galaxy init layout) and collections; become (privilege escalation), Ansible Vault (encrypt, edit, run with vault password file) |
| L222 | MC30-O06, O07, O08 | Idempotency (changed=0 on rerun); Linux and Tomcat deployment (CloudCart); diagnosing inventory, SSH authentication and playbook failures (real error messages) |
| L223 | Mastery | Mastery lab lab223: fix five faults in a CloudCart Ansible project (inventory, auth, template, handler, vault/idempotency), check.sh N of 5, clean.sh; lab info on screen; Mastery evidence |

Next domain: MC31 Secrets & Configuration Management.

**Mastery evidence:** Complete an independently verifiable scenario applying the objectives above; document results, troubleshooting, and cleanup.
