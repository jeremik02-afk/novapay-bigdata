# JG360-Tech-Solution — AWS Service Map

## 1. Objetivo

JG360-Tech-Solution es una plataforma de Data Engineering orientada a
procesamiento de datos transaccionales, analítica y preparación para
Machine Learning e Inteligencia Artificial.

La plataforma evolucionará la arquitectura inicial de NovaPay desde un
procesamiento local basado en Python, Pandas y MongoDB hacia una arquitectura
Cloud utilizando AWS.

---

## 2. Mapa de servicios

| Área | Servicio | Responsabilidad |
|---|---|---|
| Storage | Amazon S3 | Data Lake |
| Processing | AWS Glue | ETL/ELT distribuido |
| Processing | PySpark | Transformación distribuida |
| Catalog | AWS Glue Data Catalog | Catálogo y metadatos |
| Analytics | Amazon Athena | Consultas SQL sobre S3 |
| Security | AWS IAM | Identidad y control de acceso |
| Monitoring | Amazon CloudWatch | Logs y observabilidad |
| Infrastructure | Terraform | Infrastructure as Code |
| CI/CD | GitHub Actions | Automatización |
| BI | Power BI | Visualización |
| Machine Learning | Amazon SageMaker | Entrenamiento y despliegue ML |
| Generative AI | Amazon Bedrock | Capacidades de IA generativa |

---

## 3. Arquitectura lógica

