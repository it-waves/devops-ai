# MC32 Kubernetes: plan (draft, blocked on environment decision)

Objectives O01-O10 + mastery evidence (see CHECKLIST.md). Proposed restructure (owner rule: fewer, deeper lessons): 6 lessons L229-L234.

| Lesson | Objectives | Topic |
|---|---|---|
| L229 | O01, O02 | Cluster architecture, reconciliation, kubectl contexts, namespaces, inspection |
| L230 | O03, O09a | Pods, ReplicaSets, Deployments; first failures (ImagePullBackOff, Pending) |
| L231 | O04, O05 | Services and ingress; ConfigMaps, Secrets, probes, requests/limits |
| L232 | O06, O07 | PV/PVC/StorageClass; RBAC, service accounts, workload security basics |
| L233 | O08, O09, O10 | Rollout, rollback, scaling; diagnose CrashLoopBackOff, DNS, endpoints; CloudCart on the local cluster |
| L234 | Mastery | lab234 with check.sh N of 5 and clean.sh; lab info on screen; Mastery evidence |

## Environment blocker (found 2026-12-05)
- The workspace has the docker CLI only: no Docker daemon, no kubectl/kind/minikube/k3s/helm.
- A real cluster needs a downloaded binary (kind, k3s or minikube + kubectl) and a container runtime. Standing rule: do not execute downloaded binaries beyond the approved terraform, and do not circumvent the egress policy. So no cluster can be created here without owner approval.
- Rule from the owner: demos must be real; local emulation never counts as proof; label VERIFIED / PARTIALLY VERIFIED / UNVERIFIED.

Options for the owner: (a) approve downloading and running kubectl + kind or k3s in the workspace (needs a container runtime or root-capable k3s); (b) run the demos on the owner's Docker Desktop Kubernetes via the desktop bridge, recorded from the real terminal; (c) produce the domain as explained-only lessons labelled UNVERIFIED (not preferred).
