# Welcome to Saim's guide to docker

## Introduction
- In traditional teams, a project may work on one dev’s laptop but fail on another’s.<br>
- This usually happens due to different software versions, missing dependencies, or OS differences.<br>
- Ideally, you’d want a way to copy the entire setup from your teammate’s machine to yours.<br>
- Docker does exactly that — it copies code, dependencies, software, and OS into one package.<br>
- You can run that same package on your machine with just one command.
## Downloading Docker


#### ***Step 1:*** Install Docker 

##### a) Windows & macOS:

Go to the official Docker website:
https://www.docker.com/products/docker-desktop

Download the Docker Desktop installer for your operating system.

##### b) Linux:
Run the following commands in your terminal:
```bash
sudo apt update
sudo apt install docker.io -y
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER
```

---

#### ***Step 2:*** Verify Installation
Run this command in your terminal
```bash
docker --version
```
---




