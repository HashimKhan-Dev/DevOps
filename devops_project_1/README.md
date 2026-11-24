# 🚀 Automated Multi-Tier App Deployment Pipeline

A production-style DevOps project demonstrating end-to-end containerization, defensive Bash automation, Infrastructure as Code (IaC) on AWS, and GitOps workflows.

---

## 🏗️ Architecture & Tech Stack
* **Version Control:** Git & GitHub Flow (Feature branching, Conventional Commits, Pull Requests)
* **Application:** Python (Flask) lightweight web service with health-check endpoints
* **Containerization:** Docker (Multi-stage builds, layer caching optimization, non-root execution)
* **Automation & Monitoring:** Bash Scripting (`set -euo pipefail`, CLI arguments, `curl`, `grep`, log redirection)
* **Infrastructure as Code (IaC):** Terraform on AWS (VPC, Public/Private Subnets, Security Groups, EC2, `for_each` maps, Remote S3 State + DynamoDB Locking)

---

## 📋 Sprint Backlog & Engineering Tickets

### Sprint 1: Application Containerization & Local Automation

#### **TICKET-101: Repository & GitHub Flow Setup** ✅
* **Objective:** Initialize version control with strict security guardrails to prevent credential or state leaks.
* **Key Deliverables:**
  * Configure `.gitignore` to block `.env`, `*.pem`, `*.tfstate`, `.terraform/`, and `__pycache__/`.
  * Establish `main` as a protected, deployable branch and isolate active development onto feature branches.

#### **TICKET-102: Production-Hardened Multi-Stage Dockerfile** 🔄 *(In Progress)*
* **Objective:** Package the Python web application into a minimal, secure container image.
* **Key Deliverables:**
  * Build a Flask app exposing `/` and `/health` on `0.0.0.0:8080`.
  * Configure `.dockerignore` to exclude `.git`, local caches, and documentation from the build context.
  * Write a 2-stage `Dockerfile` using `python:3.12-slim` (Builder stage for `/opt/venv` dependencies; Runtime stage running as a non-root `appuser`).
  * Verify container isolation (`whoami` returns `appuser`) and HTTP responsiveness.

#### **TICKET-103: Defensive Bash Health-Check & Log Parser** ⏳
* **Objective:** Automate container monitoring and incident log extraction using Linux CLI tools.
* **Key Deliverables:**
  * Write `health_check.sh` enforcing strict error handling (`set -euo pipefail`).
  * Validate positional arguments (`$1` container name) and exit with status code `1` if missing.
  * Probe `http://localhost:8080/health` via `curl`; on failure, extract `docker logs`, filter `"ERROR"` entries using `grep`, and append timestamped alerts to `incident.log`.

---

### Sprint 2: Cloud Infrastructure with Terraform (AWS)

#### **TICKET-201: Remote State Backend & Core VPC Networking** ⏳
* **Objective:** Provision an isolated AWS network foundation with safe team state management.
* **Key Deliverables:**
  * Configure an S3 remote backend with encryption and DynamoDB state locking.
  * Provision a custom AWS VPC (`10.0.0.0/16`) with DNS hostnames enabled.
  * Deploy multi-AZ subnets dynamically using a Terraform `for_each` map loop and `locals` naming prefixes.

#### **TICKET-202: Security Groups & EC2 Compute Deployment** ⏳
* **Objective:** Launch hardened compute instances inside the custom VPC to host the containerized app.
* **Key Deliverables:**
  * Create an `aws_security_group` restricting inbound traffic strictly to HTTP (`80`/`8080`) and SSH (`22`).
  * Provision EC2 instances using variable lookups (`lookup()`) and conditional monitoring flags.
  * Output the server's public IP address via Terraform `output` blocks.

---

## 🛠️ Quick Start (Local / Codespaces)

```bash
# 1. Build the multi-stage Docker image
docker build -t devops-app:v1 .

# 2. Run the container in detached mode
docker run -d --name my-app -p 8080:8080 devops-app:v1

# 3. Verify non-root execution & health endpoint
docker exec my-app whoami
curl http://localhost:8080/health
```
