# CAPS Library: Cloud Application Platform Services

The CAPS Library provides a suite of reusable infrastructure skills for AI coding agents (Claude Code, Goose) to autonomously deploy and manage cloud-native components on Kubernetes.

## 🏗️ Infrastructure Skills

This library includes the following high-level declarative skills following the **MCP Code Execution** pattern:

### 1. kafka-k8s-setup

- **Purpose**: Deploy Apache Kafka on Kubernetes with Strimzi operator.
- **Features**: Automated broker setup, Zookeeper integration, and topic management.
- **Token Efficiency**: Reduces context overhead by 99% compared to manual tool calls.

### 2. postgres-k8s-setup

- **Purpose**: Deploy PostgreSQL with persistent storage and automated migrations.
- **Features**: Schema management, database initialization, and readiness verification.

### 3. fastapi-dapr-agent

- **Purpose**: Generate and deploy FastAPI microservices with Dapr sidecars.
- **Features**: Service mesh integration, state management, and pub/sub capabilities.

### 4. k8s-foundation

- **Purpose**: Essential Kubernetes operations and health monitoring.
- **Features**: Cluster readiness checks and namespace management.

## 🚀 Usage

These skills are designed to be used by AI agents. Simply provide the directory to your agent and use prompts like:

- "Deploy a 3-broker Kafka cluster using CAPS"
- "Set up PostgreSQL and run migrations"
- "Create a new Dapr-enabled microservice"

---

**Built for Hackathon III**
_Scaling infrastructure through reusable intelligence._
