# Azure DevSecOps Integration Project

## Project Overview

This project demonstrates the implementation of DevSecOps practices using **Azure DevOps** to build a secure CI/CD pipeline. Security is integrated into every stage of the software delivery lifecycle, including secret scanning, code quality analysis, vulnerability scanning, container image scanning, and automated deployment to Azure Kubernetes Service (AKS).

The project is designed using cost-effective Azure services and open-source security tools to demonstrate enterprise DevSecOps concepts.

---

# About Azure DevOps

**Azure DevOps** is Microsoft's DevOps platform that provides integrated services for planning, source code management, continuous integration, continuous deployment, testing, and project management.

In this project, Azure DevOps is used to:

* Store source code in Azure Repositories
* Trigger CI/CD pipelines automatically
* Execute security scanning tools
* Build Docker images
* Push images to Docker Hub
* Deploy the application to Azure Kubernetes Service (AKS)

---

# Project Objectives

* Implement a secure CI/CD pipeline using Azure DevOps
* Detect hardcoded secrets before deployment
* Perform static code quality analysis
* Scan source code and Docker images for vulnerabilities
* Build and push Docker images automatically
* Deploy the application to Azure Kubernetes Service
* Generate security reports during the pipeline execution

---

# Architecture

```text
Developer
    │
    ▼
Azure Repos
    │
    ▼
Azure DevOps Pipeline
    │
    ├──────────────► GitLeaks
    │                  │
    │                  ▼
    │          Secret Detection
    │
    ├──────────────► SonarQube
    │                  │
    │                  ▼
    │          Code Quality Analysis
    │
    ├──────────────► Trivy Filesystem Scan
    │                  │
    │                  ▼
    │        Source Vulnerability Scan
    │
    ├──────────────► Docker Build
    │
    ├──────────────► Trivy Image Scan
    │                  │
    │                  ▼
    │       Container Vulnerability Scan
    │
    ├──────────────► Docker Hub
    │
    ▼
Azure Kubernetes Service (AKS)
    │
    ▼
Running Secure Web Application
```

---

# Technology Stack

| Component                         | Technology                     |
| --------------------------------- | ------------------------------ |
| Programming Language              | Python                         |
| Web Framework                     | Flask                          |
| Frontend                          | HTML, CSS, Bootstrap           |
| Source Control                    | Azure Repos                    |
| CI/CD                             | Azure DevOps Pipelines         |
| Secret Scanning                   | GitLeaks                       |
| Static Code Analysis              | SonarQube Community Edition    |
| Dependency Scanning               | OWASP Dependency Check         |
| Filesystem Vulnerability Scanning | Trivy                          |
| Container Image Scanning          | Trivy                          |
| Containerization                  | Docker                         |
| Container Registry                | Docker Hub                     |
| Container Orchestration           | Azure Kubernetes Service (AKS) |
| Cloud Platform                    | Microsoft Azure                |

---

# Project Structure

```text
DevSecOps-Demo/

├── app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── templates/
│   ├── static/
│   └── secret-test.txt
│
├── kubernetes/
│   ├── deployment.yaml
│   └── service.yaml
│
├── security/
│   └── gitleaks.toml
│
├── reports/
│
├── azure-pipelines.yml
│
├── sonar-project.properties
│
└── README.md
```

---

# Azure Resources Used

* Resource Group
* Azure Kubernetes Service (AKS)
* Azure DevOps
* Docker Hub

---

# CI/CD Pipeline Stages

## Stage 1 – Verify Environment

This stage verifies that all required DevSecOps tools are available on the build agent.

Verified tools:

* Python
* Java
* Docker
* Git
* GitLeaks
* Sonar Scanner
* Trivy

---

## Stage 2 – GitLeaks Secret Scan

GitLeaks scans the application source code to detect hardcoded secrets before the application is built.

Examples:

* API Keys
* Passwords
* Tokens
* AWS Keys
* Custom Secrets

Output:

* GitLeaks JSON Report

---

## Stage 3 – SonarQube Code Analysis

SonarQube performs static code analysis to evaluate the overall quality and security of the application.

Checks include:

* Bugs
* Vulnerabilities
* Code Smells
* Maintainability
* Reliability
* Security Hotspots

Output:

* SonarQube Dashboard

---

## Stage 4 – OWASP Dependency Check

OWASP Dependency Check scans project dependencies and third-party libraries for publicly known security vulnerabilities (CVEs).

Reports generated include:

* HTML Report
* JSON Report
* XML Report

---

## Stage 5 – Trivy Filesystem Scan

Trivy scans the application source code and project filesystem to identify vulnerable packages and security issues before building the Docker image.

Output:

* Trivy Filesystem Report

---

## Stage 6 – Docker Build

The application is containerized by building a Docker image.

Generated image tags:

* latest
* Build ID

---

## Stage 7 – Trivy Image Scan

After the Docker image is created, Trivy scans the image for operating system and application vulnerabilities.

Output:

* Trivy Image Report

---

## Stage 8 – Push Docker Image

The validated Docker image is pushed to Docker Hub for deployment.

Repository:

```text
hariharanhb11/devsecops-demo
```

---

## Stage 9 – Deploy to Azure Kubernetes Service

The Kubernetes manifests are applied to the AKS cluster.

Deployment includes:

* Deployment
* Service
* Rollout Verification

The application becomes accessible through the Kubernetes LoadBalancer Service.

---

# Pipeline Flow

```text
Verify Environment
        │
        ▼
GitLeaks Secret Scan
        │
        ▼
SonarQube Analysis
        │
        ▼
Trivy Filesystem Scan
        │
        ▼
Docker Build
        │
        ▼
Trivy Image Scan
        │
        ▼
Docker Push
        │
        ▼
Deploy to Azure Kubernetes Service
```

---

# Security Features Implemented

* Secret Scanning using GitLeaks
* Static Application Security Testing (SAST)
* Dependency Vulnerability Scanning
* Filesystem Vulnerability Scanning
* Docker Image Vulnerability Scanning
* Secure Docker Image Build
* Automated Kubernetes Deployment
* Security Report Generation

---

# Reports Generated

| Report                        | Description                            |
| ----------------------------- | -------------------------------------- |
| GitLeaks Report               | Detects hardcoded secrets              |
| SonarQube Dashboard           | Code quality and security analysis     |
| OWASP Dependency Check Report | Dependency vulnerability analysis      |
| Trivy Filesystem Report       | Source filesystem vulnerability report |
| Trivy Image Report            | Docker image vulnerability report      |

---

# Acceptance Criteria

* Secret scanning enabled
* Static code analysis enabled
* Dependency vulnerability scanning implemented
* Filesystem vulnerability scanning enabled
* Docker image vulnerability scanning enabled
* Docker image built successfully
* Docker image pushed successfully
* Automated deployment to AKS
* Security reports generated
* Secure CI/CD pipeline implemented successfully

---

# Future Enhancements

* Integrate Azure Key Vault for centralized secret management
* Configure SonarQube Quality Gates to block insecure builds
* Add Infrastructure as Code (IaC) security scanning
* Integrate Microsoft Defender for Cloud
* Scan Kubernetes manifests for security misconfigurations
* Implement GitOps deployment using Argo CD or Flux CD
* Add automated security notifications and reporting

---

# Conclusion

This project demonstrates how DevSecOps principles can be integrated into a modern CI/CD pipeline using Azure DevOps. By combining GitLeaks, SonarQube, OWASP Dependency Check, Trivy, Docker, and Azure Kubernetes Service, the pipeline automatically validates application security, performs vulnerability analysis, builds secure container images, and deploys the application to Kubernetes, helping deliver software securely, efficiently, and consistently.
