. ./deploy.env
docker pull -q $REGISTRY/$REPO:$TAG && docker run -d --name deploy -p 8082:80 $REGISTRY/$REPO:$TAG
