# Docker Compose

## Introduction
Docker can containerize a single container but in the real world multiple containers exist.

Example a simple app could have separate containers for frontend and backend. 

Even if your team member gets the environment if both containers individually how will he run them work with each other.

Docker Compose is a YML file that gives devs the ability to run multiple docker containers and make them communicate together.

---

## How it works
After cloning a github repo `docker compose` attached. The developer will use the command.
```bash
docker-compose build
```
This command builds all the services mentioned in `docker compose` yml so that you don't have to individually  

---


```bash
docker-compose up
```
Command Creates a virtual network where both containers can talk to each other using their service names. And
starts both containers.

---


```bash
docker-compose down
```
Stops all containers and removes the network, but not the images. Like shutting down dev environment

---
To run a specific service
```bash
docker-compose run <service_name>
```
example
```bash
docker-compose run ask_for_name
```

---

[//]: # (***This command***<br>)

[//]: # (<ul>)

[//]: # (<li>Reads the docker-compose.yml.</li>)

[//]: # ()
[//]: # (<li>For each file, it uses the `build: path &#40;like ./service_1&#41;` to look for a Dockerfile.<br>)

[//]: # (And it )

[//]: # (Builds Docker images for all the services eg &#40;send_greetings and ask_for_name&#41;.</li>)

[//]: # (</ul>)

