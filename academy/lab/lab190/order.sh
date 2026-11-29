#!/bin/sh
# place one order in Cloud Cart through its API, with a cookie jar for the session
J=/tmp/cc.jar; U=localhost:8081
curl -s $U/health > /dev/null   # the health check also prepares the orders table
curl -s -c $J -b $J -H 'Content-Type: application/json' -d '{"name":"Sam Lee","email":"sam@example.com","password":"learn-compose"}' $U/api/auth/register > /dev/null
curl -s -c $J -b $J -H 'Content-Type: application/json' -d '{"email":"sam@example.com","password":"learn-compose"}' $U/api/auth/login > /dev/null
curl -s -c $J -b $J -H 'Content-Type: application/json' -d '{"productId":1,"quantity":1}' $U/api/cart/items > /dev/null
curl -s -c $J -b $J -H 'Content-Type: application/json' -d '{"name":"Sam Lee","address":"12 Oak Street","city":"Austin","zip":"73301"}' $U/api/orders | cut -c1-90
