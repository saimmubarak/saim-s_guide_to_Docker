# Lesson 1

## What is docker
Docker lets developers package code, dependencies, and environment into a container for consistent execution across systems.<br>
Example:
Ali builds a serverless app with the latest version and pushes it to GitHub. When Afzal clones it, he may face issues if his local setup has an older version.
With Docker, Afzal runs the same container Ali used — avoiding version conflicts completely.
### Docker saves the day
Docker consists of three main concepts 
<ul>
    <li>Dockerfile</li>
    <li>Image</li>
    <li>Container</li>
</ul>

A ***Dockerfile*** is a blueprint that defines the ideal environment for a project — including dependencies, software, and setup — ensuring consistency across systems.

***Docker image*** is created using a `Dockerfile` by running the following command:
```bash
docker build -t <image_name>:<tag> .
```
example
```bash
docker build -t project_image:v1.0 .
```
- **Docker image**: A snapshot built from the `Dockerfile` — like a mini virtual environment with your code, dependencies (`requirements.txt`), and OS-level setup.
- **COPY . .** in the Dockerfile adds your local project files into the image.
- **Docker container**: A running instance of the image — an isolated environment that executes your code exactly as intended.

#### How will Docker Practically help us ?

This Ali Bhai's current environment<br>
Lesson_01/<br>
├── hello_docker.py<br>
└── requirements.txt<br>

Ali Bhai adds a Dockerfile to the environment<br>
Lesson_01/<br>
          ├── app.py<br>
          ├── requirements.txt<br>
          └── Dockerfile<br>

***Task1*** Inspect `Dockerfile` placed in lesson_01 and try to learn what it does

- **Dockerfile** is a blueprint of the ideal environment for Ali Bhai's code — it contains all necessary instructions (but is not the environment itself).
- Ali Bhai pushes his code + Dockerfile to the team's GitHub repo.
- Afzal clones the repo and doesn’t need to guess dependencies or setup.
- With the Dockerfile as a guide, Afzal can recreate the exact environment by running:

```bash
docker build -t project_image:v1.0 .
```
This command builds an image that has the current version of the code with all the dependencies. And with just another command
```bash
docker run <image_name>:<tag>
```
example 
```bash
docker run project_image:v1.0
```
- Afzal can modify the code as needed.
- Rebuilding the image will include his updates.
- Running the new image ensures the latest code runs smoothly in the same environment.
