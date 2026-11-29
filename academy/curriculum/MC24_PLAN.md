# MC24 Container Registries and Software Supply Chain: plan (4 lessons, L192-L195)

Environment facts (verified): real registry:2 with htpasswd auth on localhost:5000 (bcrypt hash made by Python), docker login/push/pull, tags/digests, DELETE enabled; BuildKit attestations work (`docker build --provenance=mode=max --sbom=true --push`), read back with `docker buildx imagetools inspect --format '{{json .Provenance}}' / '{{json .SBOM}}'` (SPDX, syft inside BuildKit). Trivy vulnerability DB is NOT reachable (ghcr.io, mirror.gcr.io blocked): vulnerability report shown as a labelled illustration (as in L186); real Trivy secret/misconfig/license scans and SBOM-based denylist policy are real. cosign/syft binaries were refused by the sandbox classifier: signing is taught with a real openssl signature of the image digest plus cosign concepts (labelled).

| Lesson | Objectives | Topic |
|---|---|---|
| L192 | MC24-O01, O02, O03 | Registry, repository, tag, digest, promotion; scoped credentials; build, tag, push versioned images (1.0.0, 1.0.1, latest), pull by digest |
| L193 | MC24-O04, O05 | Vulnerabilities, dependency scanning, SBOM (real SPDX from BuildKit), provenance (real SLSA), signing concepts (openssl signature of digest) |
| L194 | MC24-O06, O07 | CI gate script: SBOM denylist, no root, digest pin; promotion dev to release by digest; retention (delete tag + garbage-collect), access control (second read-only user), immutable release references |
| L195 | MC24-O08 + mastery | Diagnose auth and pull failures (401, wrong repo, missing tag, http vs https, expired login); mastery lab lab195 with check.sh N of N |

Next domain: MC25 Cloud Computing Fundamentals.
