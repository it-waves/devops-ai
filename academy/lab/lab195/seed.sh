# Builds the shop image and pushes it to dev and release (run once, by the instructor)
D=localhost:5000
echo learn-pass | docker login $D -u learner --password-stdin >/dev/null 2>&1
docker build --pull=false -q -t $D/shop/dev:1.0.1 . >/dev/null
docker push -q $D/shop/dev:1.0.1 >/dev/null
docker tag $D/shop/dev:1.0.1 $D/shop/release:1.0.1
docker push -q $D/shop/release:1.0.1 >/dev/null
docker logout $D >/dev/null 2>&1
docker rmi $D/shop/dev:1.0.1 $D/shop/release:1.0.1 >/dev/null 2>&1
echo seeded
