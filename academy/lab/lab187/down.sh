#!/bin/sh
docker rm -f cc 2>/dev/null
docker volume rm orders 2>/dev/null
docker rmi cloudcart:3.0 cloudcart:3.1 2>/dev/null
docker ps -a
docker volume ls
