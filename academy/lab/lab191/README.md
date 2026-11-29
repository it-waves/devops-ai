Lab 191: Docker Compose mastery. Needs Docker with Compose v2. Images come from Docker Hub: postgres:16-alpine, tomcat:10.1-jre17.
1. Copy this folder.  2. cp compose.broken.yaml compose.yaml  3. sh check.sh  (0 of 4)
4. Fix three faults: a typo in a key, a health check that never succeeds, a password written in the wrong place.
   Tools: docker compose config --quiet, docker compose ps, docker compose logs, docker compose config | grep PASSWORD
5. docker compose up -d --wait, then sh order.sh, then sh check.sh  (4 of 4)
6. sh check.sh > evidence.txt   7. sh down.sh  (prints CLEAN)
