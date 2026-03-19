# CI/CD – Interview Guide

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| CI | Continuous Integration – build, test, merge on every commit |
| CD | Continuous Deployment/Delivery – auto-deploy after tests pass |
| Pipeline | Build → test → (optional) deploy |
| GitHub Actions | GitHub-native CI/CD; YAML workflows |
| Jenkins | Open-source CI; plugin-based; self-hosted |

---

## Core Concepts

### 1. CI (Continuous Integration)
- Every commit triggers build + tests.
- Catches integration issues early.
- Tools: Jenkins, GitHub Actions, GitLab CI.

### 2. CD (Continuous Deployment / Delivery)
- **Delivery**: Code always deployable; deploy is manual.
- **Deployment**: Every passing build deploys to prod automatically.

### 3. Pipeline Stages
Lint → Build → Unit Test → Integration Test → Deploy Staging → E2E → Deploy Prod

### 4. Best Practices
- Fast feedback; keep pipeline under ~10 min.
- Secrets in vault; never commit.
- Branch protection; PR required.

---

## Top 25 Interview Q&A

Q1: What is CI?
> "Continuous Integration – every commit triggers automatic build and tests. Catches integration bugs early."

Q2: What is CD?
> "Continuous Delivery: code always deployable; deploy manual. Continuous Deployment: every passing build deploys to prod automatically."

Q3: CI vs CD?
> "CI = integrate and test. CD = deploy. CI runs on every commit; CD runs after CI passes."

Q4: What is a pipeline?
> "Automated sequence: checkout → lint → build → test → deploy. Defined in YAML (e.g. GitHub Actions) or Jenkinsfile."

Q5: What is GitHub Actions?
> "GitHub's native CI/CD. Workflows in .github/workflows. Triggers: push, PR, schedule. Jobs and steps."

Q6: How do you manage secrets in CI?
> "Use platform secrets (GitHub Secrets). Never commit. Reference via env vars; mask in logs."

Q7: What is matrix strategy?
> "Run same job with different configs in parallel, e.g. Python 3.9, 3.10, 3.11."

Q8: Jenkins vs GitHub Actions?
> "Jenkins self-hosted, flexible. GitHub Actions integrated with GitHub, no infra."

Q9: What is blue-green deployment?
> "Two prod envs; route traffic to one. Deploy to idle; test; switch. Instant rollback."

Q10: What is canary deployment?
> "Deploy to small % traffic; monitor; gradually increase."

Q11–Q25: (See full Q&A in comprehensive version – caching, artifacts, branch protection, rollback, etc.)

---

## Key Talking Points
- CI: build and test on every commit.
- CD: deploy after CI passes.
- Secrets: never commit; use platform secrets.
- GitHub Actions: workflows; triggers; runners.
