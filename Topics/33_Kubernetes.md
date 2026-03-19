# Kubernetes – Interview Guide

---

## 📋 Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Pod | Smallest unit; one or more containers sharing network/storage |
| Deployment | Manages Pods; replicas, rolling update, rollback |
| Service | Stable network endpoint to reach Pods (ClusterIP, NodePort, LoadBalancer) |
| ConfigMap | Non-sensitive config; mounted as files or env |
| Secret | Sensitive data; base64-encoded; mounted as files or env |
| Ingress | HTTP routing to Services; TLS termination |
| K9s | Terminal UI for K8s; browse resources, logs, exec |

---

## 🔑 Core Concepts

### 1. Architecture

- **Control plane**: API server, scheduler, etcd, controller manager.
- **Nodes**: Run Pods; kubelet, kube-proxy, container runtime.

### 2. Pod

- Smallest deployable unit.
- One or more containers; share network namespace and volumes.
- Usually one main container; sidecars for logging, proxy.

### 3. Deployment

- Declarative: desired state (replicas, image, resource limits).
- Rolling update: gradually replace old Pods with new.
- Rollback: `kubectl rollout undo deployment/name`.

### 4. Service Types

| Type | Use |
|------|-----|
| ClusterIP | Internal only; default |
| NodePort | Expose on node port (30000–32767) |
| LoadBalancer | Cloud LB; external access |

### 5. ConfigMap & Secret

- **ConfigMap**: Key-value config; env or file mount.
- **Secret**: Sensitive; base64 (or opaque); env or file mount.

### 6. Ingress

- Routes HTTP/HTTPS to Services.
- Host/path rules; TLS termination.
- Needs Ingress controller (nginx, traefik).

### 7. Probes

- **livenessProbe**: Is the container alive? Restart if fail.
- **readinessProbe**: Ready to receive traffic? Remove from Service if fail.

### 8. Resource Requests/Limits

- **requests**: Guaranteed; scheduler uses for placement.
- **limits**: Max CPU/memory; container throttled or OOMKilled if exceeded.

---

## 💡 Top 35 Interview Q&A – Kubernetes

Q1: What is Kubernetes?
> "Container orchestrator. Manages deployment, scaling, and operations of containerized apps across a cluster of nodes. Handles scheduling, self-healing, load balancing."

Q2: Pod vs container?
> "Pod is the smallest deployable unit; it wraps one or more containers that share network and storage. Usually one main container per Pod; sidecars for logging, proxy."

Q3: What is a Deployment?
> "Manages Pods declaratively. You specify desired state (replicas, image); K8s creates/updates Pods. Handles rolling updates and rollbacks."

Q4: Deployment vs ReplicaSet?
> "Deployment manages ReplicaSets. ReplicaSet ensures N replicas of a Pod template. Deployment adds rollout strategy and history; you typically work with Deployments."

Q5: What is a Service?
> "Provides a stable network endpoint (IP/DNS) to reach Pods. Load balances across Pods. Types: ClusterIP (internal), NodePort, LoadBalancer."

Q6: ClusterIP vs NodePort vs LoadBalancer?
> "ClusterIP: internal only. NodePort: exposes on a port (30000–32767) on each node. LoadBalancer: creates cloud load balancer for external access."

Q7: What is Ingress?
> "Routes HTTP/HTTPS traffic to Services based on host and path. Handles TLS. Requires an Ingress controller (nginx, traefik)."

Q8: ConfigMap vs Secret?
> "ConfigMap for non-sensitive config. Secret for sensitive data (passwords, keys). Secrets are base64-encoded; use external secret managers in production for better security."

Q9: What is a liveness probe?
> "Periodic check; if it fails, K8s restarts the container. Use for deadlock or hung process detection."

Q10: What is a readiness probe?
> "Periodic check; if it fails, Pod is removed from Service endpoints (no traffic). Use when app is starting or temporarily unavailable. Doesn't restart."

Q11: requests vs limits?
> "requests: reserved resources; scheduler uses for placement. limits: max; container throttled (CPU) or OOMKilled (memory) if exceeded. Set both for predictable behavior."

Q12: What is a namespace?
> "Logical isolation within a cluster. Resources are namespaced (Pods, Services). Default, kube-system, etc. Use for envs (dev, staging, prod) or teams."

Q13: How do you scale a Deployment?
> "kubectl scale deployment/name --replicas=5. Or edit spec.replicas. HPA (Horizontal Pod Autoscaler) scales based on CPU/memory or custom metrics."

Q14: What is HPA?
> "Horizontal Pod Autoscaler. Scales Pods based on metrics (CPU, memory, custom). Maintains min/max replicas. Needs metrics-server or custom metrics adapter."

Q15: Rolling update vs recreate?
> "Rolling: gradually replace old Pods with new; zero downtime. Recreate: terminate all, then create new; downtime. Rolling is default for Deployments."

Q16: How do you rollback?
> "kubectl rollout undo deployment/name. Or rollout undo deployment/name --to-revision=2."

Q17: What is K9s?
> "Terminal UI for Kubernetes. Browse Pods, Deployments, Services; view logs, exec into containers; perform operations without long kubectl commands."

Q18: How do you debug a failing Pod?
> "kubectl describe pod <name> for events; kubectl logs <pod> [-c container]; kubectl exec -it <pod> -- /bin/sh. Check probes, resource limits, image pull."

Q19: What is a PersistentVolume (PV) and PersistentVolumeClaim (PVC)?
> "PV is storage in the cluster. PVC is a request for storage by a Pod. PVC binds to PV; Pod mounts PVC. Abstracts underlying storage (NFS, cloud disk)."

Q20: What is a DaemonSet?
> "Ensures all (or some) nodes run a copy of a Pod. Use for node-level agents: logging, monitoring, storage."

Q21: What is a Job?
> "Runs Pods to completion (exit 0). For batch work. CronJob runs Jobs on a schedule."

Q22: What is a StatefulSet?
> "For stateful apps (e.g. DBs). Stable network identity (pod-0, pod-1); stable storage per Pod; ordered deploy/scale."

Q23: How do you get logs from multiple Pods?
> "kubectl logs -l app=myapp --all-containers=true. Or use a log aggregation tool (EFK, Loki)."

Q24: What is the control plane?
> "API server, scheduler, etcd, controller manager. Manages cluster state. Usually on dedicated master nodes."

Q25: What is etcd?
> "Distributed key-value store. Holds cluster state (Pods, Services, etc.). Back up etcd for disaster recovery."

Q26: What is kubelet?
> "Runs on each node. Ensures containers in Pods are running. Reports node and Pod status to control plane."

Q27: What is kube-proxy?
> "Runs on each node. Implements Service abstraction; forwards traffic to Pods. Uses iptables or IPVS."

Q28: How do you deploy a new image?
> "Update image in Deployment: kubectl set image deployment/name container=img:tag. Or edit and apply. Triggers rolling update."

Q29: What is a Headless Service?
> "ClusterIP: None. Returns Pod IPs directly; no load balancing. Used by StatefulSets for stable DNS (pod-0.svc.namespace.svc.cluster.local)."

Q30: What is a Sidecar container?
> "Additional container in a Pod that supports the main container. E.g. log shipper, proxy, init. Shares network with main."

Q31: What is init container?
> "Runs before main containers. Must complete successfully. Use for setup (migrate DB, wait for dependency)."

Q32: How do you handle config changes?
> "ConfigMap/Secret mounted as files or env. Pods don't auto-restart when ConfigMap changes; may need to rollout restart or use tools that watch and reload."

Q33: What is a ServiceAccount?
> "Identity for Pods. Used for RBAC; Pods authenticate to API server. Default SA in each namespace."

Q34: What is RBAC?
> "Role-Based Access Control. Roles define permissions; RoleBindings bind to users/groups/ServiceAccounts. Control who can do what in the cluster."

Q35: How do you run Kubernetes locally?
> "Minikube, kind (Kubernetes in Docker), Docker Desktop Kubernetes. Good for dev and testing."

---

## 📊 Key Talking Points

- Pod: smallest unit; containers share network/storage.
- Deployment: manages Pods; rolling update; rollback.
- Service: stable endpoint; ClusterIP, NodePort, LoadBalancer.
- Probes: liveness (restart) vs readiness (no traffic).
- K9s: terminal UI for day-to-day ops.

---

## 📁 See Also

- [32_Docker.md](32_Docker.md) – Containers
- [31_CI_CD.md](31_CI_CD.md) – CI/CD
- [0_MASTER_INDEX](00_MASTER_INDEX.md) – All topics
