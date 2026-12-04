# AWS Cloud Simulator & Containerised Microservice

A hands-on DevOps learning project demonstrating how a Python web application is containerised securely with Docker, monitored using defensive Bash scripting, and deployed onto repeatable AWS infrastructure defined with Terraform.

> **Transparency & Learning Note:** As a T Level Software Development student building my first end-to-end DevOps project, I used AI tools as a learning aid to help structure boilerplate configurations and troubleshoot syntax. Every file in this repository has been reviewed, tested, and broken down by me so I understand *why* each engineering decision is made—not just how to run it.

---

## 🏗️ Architecture Overview

```text
[ Developer / Git ] 
       │
       ▼
[ Terraform (IaC) ] ──► Provisions AWS VPC, Subnets (for_each), Security Groups & EC2
       │
       ▼
[ Docker Container ] ──► Multi-stage Python 3.12-slim image running Flask as non-root user
       │
       ▼
[ Bash Automation ]  ──► health_check.sh probes /health & extracts logs on failure
```

---

## 🛠️ Tech Stack & Why Each Tool Is Used

### 1. Application Layer — Python (`Flask`)
* **What it does:** Serves a lightweight web application (`app.py`) on port `8080` with dedicated status and `/health` endpoints.
* **Why it's used:** In real-world DevOps and cloud platforms, load balancers and container orchestrators constantly ping a `/health` endpoint to verify that a service is alive before routing user traffic to it.

### 2. Containerisation — `Docker` (Multi-Stage & Hardened)
* **What it does:** Packages the Python app and its dependencies into a portable image (`Dockerfile`) alongside a `.dockerignore` file.
* **Why these patterns matter:**
  * **Multi-stage build (`builder` -> `runtime`):** Separates dependency installation (in `/opt/venv`) from the final runtime image, keeping the container smaller, faster to deploy, and free of unnecessary build tools.
  * **Non-root user (`appuser`):** By default, Docker containers run as `root`. Creating and switching to `appuser` limits potential damage if the application is ever compromised.
  * **`.dockerignore`:** Prevents `.git` history, virtual environments, and Terraform files from bloating the build context or leaking into the image.

### 3. Automation & Monitoring — `Bash` (`health_check.sh`)
* **What it does:** Checks if the running container responds to HTTP requests and automatically captures error logs if it fails.
* **Why these patterns matter:**
  * **`set -euo pipefail`:** Forces the script to exit immediately on errors, unset variables, or failed piped commands instead of silently continuing in a broken state.
  * **Automated Incident Capture:** Uses `curl` to test the endpoint and combines `docker logs` with `grep` to extract `"ERROR"` lines into `incident.log`—simulating basic automated triage.

### 4. Infrastructure as Code — `Terraform` (`AWS`)
* **What it does:** Defines the cloud network (`main.tf`) and compute resources (`compute.tf`) declaratively in code rather than clicking manually in the AWS Console.
* **Why these patterns matter:**
  * **Custom VPC & Subnets:** Isolates the application inside its own virtual network (`10.0.0.0/16`) with distinct public and private subnets.
  * **`for_each` Loops & `locals`:** Instead of copy-pasting subnet blocks repeatedly, `for_each` loops over a map variable to create multiple subnets dynamically with consistent naming tags.
  * **Security Groups:** Acts as a virtual firewall restricting inbound traffic strictly to required application and management ports.

---

## 🚀 Quick Start (Local or GitHub Codespaces)

```bash
# 1. Build the multi-stage Docker image
docker build -t devops-app:v1 .

# 2. Run the container in the background on port 8080
docker run -d --name my-app -p 8080:8080 devops-app:v1

# 3. Verify the container is running as a non-root user
docker exec my-app whoami
# Expected output: appuser

# 4. Run the automated Bash health check
chmod +x health_check.sh
./health_check.sh my-app
```

---

## 📈 Roadmap / Next Improvements
* [ ] Complete `provider.tf`, `variables.tf`, and `outputs.tf` along with an Internet Gateway and Route Table for full live AWS deployment.
* [ ] Replace Flask's development server with **Gunicorn** for production WSGI handling.
* [ ] Add a **GitHub Actions CI workflow** to automatically validate Terraform syntax and test the Docker build on every push.
