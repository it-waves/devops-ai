# MC31 Secrets and Configuration Management: plan (5 lessons, L224-L228; 8 objectives restructured per owner rule)

Environment (decided, free only): real shell and git in the workspace (git history, env vars, openssl, a real Python/Flask-free CloudCart config reader), the user's real AWS account in signed-in Chrome for IAM (least privilege) and SSM Parameter Store standard parameters (free), real GitHub Actions secrets on a throwaway repo under it-waves (free), Ansible Vault from MC30. No account name or number on screen. Delete everything created. Any lab step I cannot run for real is labelled and the lab is marked PARTIALLY VERIFIED or UNVERIFIED. Galaxy and most hosts are blocked from the workspace shell: do not circumvent.

| Lesson | Objectives | Topic |
|---|---|---|
| L224 | MC31-O01, O02 | Public configuration vs credentials vs tokens vs certificates; hardcoded-secret risks and leakage paths (git history, logs, images, CI output), with a fake token in a throwaway repo; .gitignore and scanning |
| L225 | MC31-O03, O04 | Environment configuration and secret injection (env vars, files, 12-factor); least privilege and scoped machine identities (real AWS IAM scoped policy) |
| L226 | MC31-O05, O06 | Rotation, revocation, audit trails; a supported secret store with runtime and CI (AWS SSM Parameter Store, GitHub Actions secrets) |
| L227 | MC31-O07, O08 | Certificates (openssl, expiry, renewal) and safe configuration changes; recover from an intentionally leaked lab credential |
| L228 | Mastery | Mastery lab lab228 with check.sh N of 5 and clean.sh; lab info on screen; Mastery evidence |

Next domain: MC32 Kubernetes.

**Mastery evidence:** Complete an independently verifiable scenario applying the objectives above; document results, troubleshooting, and cleanup.
