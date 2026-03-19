# AWS Basics – Interview Guide

---

## DB Load Tracker

- **RDS**: CloudWatch metrics: `CPUUtilization`, `DatabaseConnections`, `ReadIOPS`, `WriteIOPS`.
- **DynamoDB**: `ConsumedReadCapacityUnits`, `ConsumedWriteCapacityUnits`; provisioned vs on-demand.
- **Redshift**: `CPUUtilization`, `DatabaseConnections`, query queues.

---

## Pods Health (EKS / Kubernetes)

- **Liveness**: Is the app running? Fails → restart.
- **Readiness**: Ready for traffic? Fails → remove from LB.
- **kubectl**: `kubectl get pods`, `kubectl describe pod`, `kubectl logs`.

---

## CloudWatch

- **Metrics**: CPU, memory, request count; custom metrics.
- **Logs**: Centralized log groups; Logs Insights (query).
- **Alarms**: Threshold → SNS (email, Lambda).
- **Dashboards**: Custom charts.

---

## Kubernetes Basics

- **Pod**: Smallest unit; one or more containers.
- **Deployment**: Manages replicas, rolling updates.
- **Service**: Stable network; ClusterIP, LoadBalancer, NodePort.
- **ConfigMap / Secret**: Config and sensitive data.
