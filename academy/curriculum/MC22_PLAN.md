# MC22 Docker: plan (decided 2026-11-28, autonomous)

Environment check 2026-11-28: dockerd 29.9 starts in the workspace (`nohup dockerd &`), overlayfs, Docker Hub pulls work (alpine ok). Blocked: ghcr.io, quay.io, mirror.gcr.io, public.ecr.aws, Trivy and Grype vulnerability databases. So: real Docker Hub images and a real local registry (registry:2) for push; image scanning must be checked in L186 (Trivy secret and misconfig scans need no database; a vulnerability scan needs the DB, test first, else show it as a labelled illustration). Disk is tight (about 1.4 GB): pull small images, remove them after each recording, reuse ~/.m2 for Maven.

CloudCart: this domain produces the Dockerfile for CloudCart (roadmap v2 lands after MC23 Compose). Tomcat 10.1 + Java 17, same WAR from cloudcart/ (Maven).

Lessons (four, L184-L187, numbers follow production order):
| Lesson | Objectives | Working title | Live demo |
|---|---|---|---|
| L184 | MC22-O01, O02 | Docker for Beginners: Images, Containers, Layers and Isolation, Live | pull, run, ps, logs, exec, inspect, stats, stop/rm; two containers see different process lists and file systems; layers via history |
| L185 | MC22-O03, O04, O05 | Docker for CloudCart: Dockerfile, Build, Tag, Push, Ports, Volumes, Networks, Live | Dockerfile on tomcat:10.1-jre17, .dockerignore, build cache, tag, run -p, -e, volume survives rm, user network name lookup, push to local registry:2 |
| L186 | MC22-O06, O07 | Docker Smaller and Safer: Multi-Stage Builds, Nonroot, Secrets, Image Scanning, Live | multi-stage Maven build, size before/after, USER nonroot, leaked secret in layer (history) then fix, scan |
| L187 | MC22-O08 + mastery | Docker Troubleshooting and Mastery Lab: Image, Startup, Network, Storage Failures, Live | break four ways, diagnose, fix; lab check N of N; evidence; lab down |

Restructure note: kept at four (domain is large; each lesson 12-17 min). Lab files go under academy/lab/lab187 in the repo (shown on screen in L187 only).
