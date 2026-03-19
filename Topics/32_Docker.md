# Docker – Interview Guide

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Image | Read-only template; layers; built from Dockerfile |
| Container | Running instance; isolated process + filesystem |
| Dockerfile | FROM, RUN, COPY, CMD instructions |
| docker-compose | Multi-container; services, networks, volumes |
| Volume | Persistent storage outside container |

---

## Core Concepts

### 1. Image vs Container
- Image: immutable template. Container: running instance with writable layer.

### 2. Dockerfile
- FROM, RUN, COPY, WORKDIR, ENV, EXPOSE, CMD, ENTRYPOINT.

### 3. CMD vs ENTRYPOINT
- CMD: default command; overridable. ENTRYPOINT: executable; CMD = args.

### 4. Multi-Stage Builds
- Build in one stage; copy artifact to minimal final stage. Smaller image.

### 5. Volumes
- Persist data. -v host:container or named volumes.

---

## Top 30 Interview Q&A

Q1: Image vs container?
> "Image is read-only template. Container is running instance with writable layer."

Q2: What is a Dockerfile?
> "Instructions to build image: FROM, RUN, COPY, CMD. Each instruction adds a layer."

Q3: CMD vs ENTRYPOINT?
> "CMD = default command/args; overridable. ENTRYPOINT = executable; CMD becomes args."

Q4: How reduce image size?
> "Slim/alpine base; multi-stage builds; .dockerignore; minimize layers."

Q5: What is multi-stage build?
> "Multiple FROM. Build stage produces artifact; final stage copies only that. Smaller image."

Q6: Volume vs bind mount?
> "Volume = Docker-managed. Bind mount = host path. Volumes portable."

Q7: What is docker-compose?
> "Multi-container apps in YAML. Services, networks, volumes. docker-compose up."

Q8: How handle secrets?
> "Never in image. Env vars at runtime; Docker secrets; mount from vault."

Q9: Docker vs VM?
> "Containers share kernel; lighter. VMs have full OS each."

Q10: docker stop vs kill?
> "stop = SIGTERM then SIGKILL (graceful). kill = SIGKILL immediately."

(Full Q11–Q30: layers, ADD vs COPY, healthcheck, network, registry, USER, etc.)

---

## Key Talking Points
- Image: layers; Dockerfile. Container: ephemeral; use volumes for data.
- Multi-stage: smaller images.
- docker-compose: multi-container.
- Never put secrets in images.
