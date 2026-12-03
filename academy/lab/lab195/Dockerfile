FROM alpine:3.20
CMD ["sh", "-c", "while true; do printf 'HTTP/1.1 200 OK\\r\\nContent-Type: application/json\\r\\nConnection: close\\r\\n\\r\\n{\"status\":\"UP\"}' | nc -l -p 80; done"]
