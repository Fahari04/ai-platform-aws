# AI Platform Architecture on AWS

A production-ready reference architecture for building scalable, secure, and cost-efficient AI-powered applications on AWS.

## Overview

This project implements a cloud-native AI platform using:
- **Compute**: Amazon ECS on Fargate with Application Load Balancer
- **AI/ML**: Amazon Bedrock (Claude Haiku), LangGraph for agent orchestration, MCP support
- **Event-Driven**: Amazon SQS + EventBridge Scheduler
- **Data**: Amazon RDS PostgreSQL Multi-AZ, Amazon S3
- **Security**: VPC with private subnets, AWS WAF, IAM, Secrets Manager, VPC Endpoints
- **Observability**: CloudWatch, X-Ray, SNS
- **CI/CD**: GitLab CI with OIDC to IAM

## Architecture Diagram

![AI Platform Architecture](diagrams/architecture.png)

## Key Components

### Frontend
- Landing site and SPA hosted on S3 + CloudFront
- Route 53 for DNS

### Backend
- ECS Fargate cluster in private subnets
- Services: `api` (REST/SSE/MCP), `worker`, `catalog`, `tracking`, `run tasks`
- Internal ALB
- LangGraph assistant loop inside the API service

### Data Layer
- RDS PostgreSQL 17 Multi-AZ in private database subnets
- S3 for static assets and artifacts

### External Integrations
- OpenAI, Perplexity, Gemini API
- Shopify, Google Sign-In, Cloudflare Turnstile, Slack, Stripe

## Project Structure

```
ai-platform-aws/
├── app/
│   ├── api/          # FastAPI + LangGraph API service
│   ├── worker/       # SQS workers
│   └── frontend/     # React SPA
├── infra/
│   └── terraform/    # Infrastructure as Code
├── diagrams/
│   └── architecture.png
├── docs/
├── docker-compose.yml
└── README.md
```

## Getting Started

### Prerequisites
- AWS CLI configured
- Terraform >= 1.5
- Docker
- Python 3.12+

### Local Development
```bash
docker-compose up
```

### Deploy to AWS
```bash
cd infra/terraform
terraform init
terraform plan
terraform apply
```

## Design Decisions & Trade-offs

This is one possible architectural approach. Design decisions depend on:
- Workload requirements and scale
- Latency vs. cost trade-offs
- Security and compliance needs
- Team expertise

Feedback and alternative perspectives are welcome.

## License

MIT
