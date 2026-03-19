# Azure AI Stack – Interview Guide

---

## Azure OpenAI

- **Service**: Hosted OpenAI models (GPT-4, GPT-3.5, embeddings) on Azure.
- **Endpoints**: Deploy model → get endpoint + key; use OpenAI SDK with `api_base=Azure_URL`.
- **Use**: RAG, chat, embeddings; enterprise compliance, private network.

---

## Azure AI Foundry (AI Studio)

- **Purpose**: Build Gen AI apps (models, RAG, agents, safety).
- **Features**: Model catalog, prompt flow, vector store, agents, content filters.
- **vs OpenAI direct**: Azure adds enterprise controls, RBAC, regional deployment.

---

## Azure Data Pipelines

- **Azure Data Factory (ADF)**: ETL/ELT; pipelines, activities, linked services, triggers.
- **Copy activity**: Source → Sink (Blob, SQL, HTTP).
- **Data Flow**: Spark-based transform; mapping or code.
- **Trigger**: Schedule, event, manual.

---

## Basic Azure Services

| Service | Purpose |
|---------|---------|
| Blob Storage | Object storage (files, data lake) |
| Key Vault | Secrets, certs, keys |
| App Service | Web apps, APIs |
| AKS | Managed Kubernetes |
| Log Analytics | Centralized logs, KQL |
| Application Insights | APM, traces, exceptions |
