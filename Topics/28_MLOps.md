# MLOps – Detailed Interview Guide

---

## 1. Pipeline

```
Data → Train → Validate → Deploy → Monitor → Retrain
```

**Q: MLOps?**  
A: ML operations; CI/CD for models; versioning, deployment, monitoring.

---

## 2. Experiment Tracking

- **MLflow**: Runs, params, metrics, artifacts
- **Weights & Biases (W&B)**: Experiments, plots
- Log: params, metrics, model, artifacts

**Q: MLflow components?**  
A: Tracking (runs), Projects (reproduce), Models (registry), Model Registry.

**Q: Why track experiments?**  
A: Reproducibility; compare runs; pick best; audit.

---

## 3. Model Registry

- Version models; stage (staging, production)
- Promote after validation
- Rollback if needed

**Q: Model registry?**  
A: Version models; staging/production; promote/rollback.

---

## 4. Feature Store

- Central storage for features
- Train and serve use same features
- Avoid train–serve skew

**Q: Feature store?**  
A: Single source for features; consistency between train and serve.

**Q: Train–serve skew?**  
A: Features differ at train vs inference; feature store reduces this.

---

## 5. Deployment

- **Batch**: Scheduled; predictions on batch
- **Online**: Real-time API; low latency
- **Edge**: On-device

**Q: Batch vs online?**  
A: Batch = scheduled, bulk; Online = real-time, per request.

---

## 6. Monitoring

- **Data drift**: Input distribution changes
- **Model drift**: Performance degrades
- **Latency**, **throughput**, **errors**

**Q: Model drift?**  
A: Performance degrades over time; retrain or collect new data.

**Q: Data drift?**  
A: Input distribution changes; model may perform poorly.

---

## 7. Orchestration

- **Airflow**: DAGs; schedule, retry
- **Kubeflow**: K8s-native ML pipelines
- **Prefect**: Modern workflow engine

**Q: Airflow?**  
A: DAG-based; schedule tasks; retry; dependencies.

---

## 8. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | MLOps? | ML operations; CI/CD, deploy, monitor |
| 2 | MLflow? | Tracking, registry, reproducibility |
| 3 | Model drift? | Performance degrades; retrain |
| 4 | Data drift? | Input distribution changes |
| 5 | Feature store? | Central features; train–serve consistency |
| 6 | Batch vs online? | Scheduled vs real-time |
| 7 | Model registry? | Version; staging/production |
| 8 | Airflow? | DAG orchestration |
| 9 | Train–serve skew? | Feature mismatch; feature store helps |
| 10 | A/B test model? | Split traffic; compare metrics |
