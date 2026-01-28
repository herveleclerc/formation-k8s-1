# Build

```bash
sudo apt-get update
sudo apt-get install ca-certificates curl gnupg

sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

echo \
  "deb [arch="$(dpkg --print-architecture)" signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update


sudo apt-get install docker-ce-cli docker-buildx-plugin

```



```bash
docker buildx create --bootstrap --name=kube --driver=kubernetes --driver-opt=namespace=buildkit

kubectl -n buildkit get deployments

docker buildx \                                                                                                                                           92.169.72.19 ─╯
build \
--builder=kube \
--platform=linux/amd64 \
-t herveleclerc/formation-k8s-1:latest \
--push -f Dockerfile .

docker buildx build --builder=kube --platform=linux/amd64 -t herveleclerc/formation-k8s-1:latest --output type=docker . > image.tar
```
