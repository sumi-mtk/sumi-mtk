#!/usr/bin/env python3
"""
Icon lookup helper for cloud architecture diagrams.
Searches draw.io shape styles for AWS, Azure, and GCP service icons.

Usage:
    python icon_lookup.py <search_term> [provider]
    python icon_lookup.py lambda aws
    python icon_lookup.py vm azure
    python icon_lookup.py compute gcp
    python icon_lookup.py --list aws     # List all icons for provider
"""

import sys
import json
from typing import Dict, List, Optional

# AWS 4.0 Icons mapping
AWS_ICONS = {
    # Compute
    "ec2": {"resIcon": "mxgraph.aws4.ec2", "category": "compute", "name": "Amazon EC2"},
    "lambda": {"resIcon": "mxgraph.aws4.lambda_function", "category": "compute", "name": "AWS Lambda"},
    "ecs": {"resIcon": "mxgraph.aws4.ecs", "category": "compute", "name": "Amazon ECS"},
    "eks": {"resIcon": "mxgraph.aws4.eks", "category": "compute", "name": "Amazon EKS"},
    "fargate": {"resIcon": "mxgraph.aws4.fargate", "category": "compute", "name": "AWS Fargate"},
    "batch": {"resIcon": "mxgraph.aws4.batch", "category": "compute", "name": "AWS Batch"},
    "app_runner": {"resIcon": "mxgraph.aws4.app_runner", "category": "compute", "name": "AWS App Runner"},

    # Networking
    "vpc": {"resIcon": "mxgraph.aws4.vpc", "category": "networking", "name": "Amazon VPC"},
    "cloudfront": {"resIcon": "mxgraph.aws4.cloudfront", "category": "networking", "name": "Amazon CloudFront"},
    "route53": {"resIcon": "mxgraph.aws4.route_53", "category": "networking", "name": "Amazon Route 53"},
    "api_gateway": {"resIcon": "mxgraph.aws4.api_gateway", "category": "networking", "name": "Amazon API Gateway"},
    "alb": {"resIcon": "mxgraph.aws4.elastic_load_balancing", "category": "networking", "name": "Elastic Load Balancing"},
    "elb": {"resIcon": "mxgraph.aws4.elastic_load_balancing", "category": "networking", "name": "Elastic Load Balancing"},
    "nat_gateway": {"resIcon": "mxgraph.aws4.nat_gateway", "category": "networking", "name": "NAT Gateway"},
    "internet_gateway": {"resIcon": "mxgraph.aws4.internet_gateway", "category": "networking", "name": "Internet Gateway"},
    "transit_gateway": {"resIcon": "mxgraph.aws4.transit_gateway", "category": "networking", "name": "Transit Gateway"},
    "direct_connect": {"resIcon": "mxgraph.aws4.direct_connect", "category": "networking", "name": "AWS Direct Connect"},
    "global_accelerator": {"resIcon": "mxgraph.aws4.global_accelerator", "category": "networking", "name": "Global Accelerator"},

    # Storage
    "s3": {"resIcon": "mxgraph.aws4.s3", "category": "storage", "name": "Amazon S3"},
    "efs": {"resIcon": "mxgraph.aws4.efs", "category": "storage", "name": "Amazon EFS"},
    "ebs": {"resIcon": "mxgraph.aws4.ebs", "category": "storage", "name": "Amazon EBS"},
    "fsx": {"resIcon": "mxgraph.aws4.fsx", "category": "storage", "name": "Amazon FSx"},
    "glacier": {"resIcon": "mxgraph.aws4.glacier", "category": "storage", "name": "S3 Glacier"},
    "backup": {"resIcon": "mxgraph.aws4.backup", "category": "storage", "name": "AWS Backup"},

    # Database
    "rds": {"resIcon": "mxgraph.aws4.rds", "category": "database", "name": "Amazon RDS"},
    "aurora": {"resIcon": "mxgraph.aws4.aurora", "category": "database", "name": "Amazon Aurora"},
    "dynamodb": {"resIcon": "mxgraph.aws4.dynamodb", "category": "database", "name": "Amazon DynamoDB"},
    "elasticache": {"resIcon": "mxgraph.aws4.elasticache", "category": "database", "name": "Amazon ElastiCache"},
    "redshift": {"resIcon": "mxgraph.aws4.redshift", "category": "database", "name": "Amazon Redshift"},
    "neptune": {"resIcon": "mxgraph.aws4.neptune", "category": "database", "name": "Amazon Neptune"},
    "documentdb": {"resIcon": "mxgraph.aws4.documentdb", "category": "database", "name": "Amazon DocumentDB"},
    "memorydb": {"resIcon": "mxgraph.aws4.memorydb", "category": "database", "name": "Amazon MemoryDB"},
    "timestream": {"resIcon": "mxgraph.aws4.timestream", "category": "database", "name": "Amazon Timestream"},

    # Security
    "iam": {"resIcon": "mxgraph.aws4.identity_and_access_management_iam", "category": "security", "name": "AWS IAM"},
    "cognito": {"resIcon": "mxgraph.aws4.cognito", "category": "security", "name": "Amazon Cognito"},
    "kms": {"resIcon": "mxgraph.aws4.key_management_service", "category": "security", "name": "AWS KMS"},
    "secrets_manager": {"resIcon": "mxgraph.aws4.secrets_manager", "category": "security", "name": "Secrets Manager"},
    "waf": {"resIcon": "mxgraph.aws4.waf", "category": "security", "name": "AWS WAF"},
    "shield": {"resIcon": "mxgraph.aws4.shield", "category": "security", "name": "AWS Shield"},
    "guardduty": {"resIcon": "mxgraph.aws4.guardduty", "category": "security", "name": "Amazon GuardDuty"},
    "acm": {"resIcon": "mxgraph.aws4.certificate_manager", "category": "security", "name": "ACM"},

    # App Integration
    "sqs": {"resIcon": "mxgraph.aws4.sqs", "category": "integration", "name": "Amazon SQS"},
    "sns": {"resIcon": "mxgraph.aws4.sns", "category": "integration", "name": "Amazon SNS"},
    "eventbridge": {"resIcon": "mxgraph.aws4.eventbridge", "category": "integration", "name": "Amazon EventBridge"},
    "step_functions": {"resIcon": "mxgraph.aws4.step_functions", "category": "integration", "name": "Step Functions"},
    "appsync": {"resIcon": "mxgraph.aws4.appsync", "category": "integration", "name": "AWS AppSync"},
    "mq": {"resIcon": "mxgraph.aws4.mq", "category": "integration", "name": "Amazon MQ"},
    "kinesis": {"resIcon": "mxgraph.aws4.kinesis", "category": "integration", "name": "Amazon Kinesis"},

    # AI/ML
    "bedrock": {"resIcon": "mxgraph.aws4.bedrock", "category": "ai_ml", "name": "Amazon Bedrock"},
    "sagemaker": {"resIcon": "mxgraph.aws4.sagemaker", "category": "ai_ml", "name": "Amazon SageMaker"},
    "comprehend": {"resIcon": "mxgraph.aws4.comprehend", "category": "ai_ml", "name": "Amazon Comprehend"},
    "rekognition": {"resIcon": "mxgraph.aws4.rekognition", "category": "ai_ml", "name": "Amazon Rekognition"},
    "polly": {"resIcon": "mxgraph.aws4.polly", "category": "ai_ml", "name": "Amazon Polly"},
    "transcribe": {"resIcon": "mxgraph.aws4.transcribe", "category": "ai_ml", "name": "Amazon Transcribe"},
    "translate": {"resIcon": "mxgraph.aws4.translate", "category": "ai_ml", "name": "Amazon Translate"},
    "textract": {"resIcon": "mxgraph.aws4.textract", "category": "ai_ml", "name": "Amazon Textract"},
    "lex": {"resIcon": "mxgraph.aws4.lex", "category": "ai_ml", "name": "Amazon Lex"},
    "kendra": {"resIcon": "mxgraph.aws4.kendra", "category": "ai_ml", "name": "Amazon Kendra"},
    "q_business": {"resIcon": "mxgraph.aws4.q_business", "category": "ai_ml", "name": "Amazon Q Business"},

    # Analytics
    "athena": {"resIcon": "mxgraph.aws4.athena", "category": "analytics", "name": "Amazon Athena"},
    "glue": {"resIcon": "mxgraph.aws4.glue", "category": "analytics", "name": "AWS Glue"},
    "emr": {"resIcon": "mxgraph.aws4.emr", "category": "analytics", "name": "Amazon EMR"},
    "quicksight": {"resIcon": "mxgraph.aws4.quicksight", "category": "analytics", "name": "Amazon QuickSight"},
    "opensearch": {"resIcon": "mxgraph.aws4.elasticsearch_service", "category": "analytics", "name": "Amazon OpenSearch"},
    "lake_formation": {"resIcon": "mxgraph.aws4.lake_formation", "category": "analytics", "name": "Lake Formation"},

    # Management
    "cloudwatch": {"resIcon": "mxgraph.aws4.cloudwatch", "category": "management", "name": "Amazon CloudWatch"},
    "cloudformation": {"resIcon": "mxgraph.aws4.cloudformation", "category": "management", "name": "CloudFormation"},
    "cloudtrail": {"resIcon": "mxgraph.aws4.cloudtrail", "category": "management", "name": "AWS CloudTrail"},
    "config": {"resIcon": "mxgraph.aws4.config", "category": "management", "name": "AWS Config"},
    "systems_manager": {"resIcon": "mxgraph.aws4.systems_manager", "category": "management", "name": "Systems Manager"},
    "xray": {"resIcon": "mxgraph.aws4.xray", "category": "management", "name": "AWS X-Ray"},

    # Containers
    "ecr": {"resIcon": "mxgraph.aws4.ecr", "category": "containers", "name": "Amazon ECR"},

    # Generic
    "users": {"resIcon": "mxgraph.aws4.users", "category": "general", "name": "Users"},
    "internet": {"resIcon": "mxgraph.aws4.internet", "category": "general", "name": "Internet"},
    "server": {"resIcon": "mxgraph.aws4.traditional_server", "category": "general", "name": "On-Premises"},
    "mobile": {"resIcon": "mxgraph.aws4.mobile_client", "category": "general", "name": "Mobile Client"},
}

# Category colors for AWS
AWS_COLORS = {
    "compute": {"fill": "#ED7100", "gradient": "#F78E04"},
    "storage": {"fill": "#7AA116", "gradient": "#89B527"},
    "database": {"fill": "#3334B9", "gradient": "#4455CE"},
    "networking": {"fill": "#8C4FFF", "gradient": "#A166FF"},
    "security": {"fill": "#DD344C", "gradient": "#EB5765"},
    "integration": {"fill": "#E7157B", "gradient": "#F0478F"},
    "ai_ml": {"fill": "#01A88D", "gradient": "#1DBF9F"},
    "analytics": {"fill": "#8C4FFF", "gradient": "#A166FF"},
    "management": {"fill": "#E7157B", "gradient": "#F0478F"},
    "containers": {"fill": "#ED7100", "gradient": "#F78E04"},
    "general": {"fill": "#232F3E", "gradient": "#232F3E"},
}

# Azure Icons mapping (basic)
AZURE_ICONS = {
    "vm": {"shape": "mxgraph.azure.virtual_machine", "category": "compute", "name": "Virtual Machine"},
    "app_service": {"shape": "mxgraph.azure.app_services", "category": "compute", "name": "App Service"},
    "functions": {"shape": "mxgraph.azure.function_apps", "category": "compute", "name": "Azure Functions"},
    "aks": {"shape": "mxgraph.azure.kubernetes_services", "category": "compute", "name": "AKS"},
    "vnet": {"shape": "mxgraph.azure.virtual_network", "category": "networking", "name": "Virtual Network"},
    "load_balancer": {"shape": "mxgraph.azure.load_balancer", "category": "networking", "name": "Load Balancer"},
    "app_gateway": {"shape": "mxgraph.azure.application_gateway", "category": "networking", "name": "Application Gateway"},
    "storage": {"shape": "mxgraph.azure.storage_accounts", "category": "storage", "name": "Storage Account"},
    "sql": {"shape": "mxgraph.azure.sql_database", "category": "database", "name": "SQL Database"},
    "cosmos": {"shape": "mxgraph.azure.cosmos_db", "category": "database", "name": "Cosmos DB"},
    "openai": {"shape": "mxgraph.azure.azure_openai", "category": "ai_ml", "name": "Azure OpenAI"},
    "ai_foundry": {"shape": "mxgraph.azure.ai_foundry", "category": "ai_ml", "name": "AI Foundry"},
    "service_bus": {"shape": "mxgraph.azure.service_bus", "category": "integration", "name": "Service Bus"},
    "event_grid": {"shape": "mxgraph.azure.event_grid", "category": "integration", "name": "Event Grid"},
    "key_vault": {"shape": "mxgraph.azure.key_vault", "category": "security", "name": "Key Vault"},
    "entra": {"shape": "mxgraph.azure.entra_id", "category": "security", "name": "Entra ID"},
}

# GCP Icons mapping (basic)
GCP_ICONS = {
    "compute_engine": {"shape": "mxgraph.gcp.compute_engine", "category": "compute", "name": "Compute Engine"},
    "cloud_functions": {"shape": "mxgraph.gcp.cloud_functions", "category": "compute", "name": "Cloud Functions"},
    "cloud_run": {"shape": "mxgraph.gcp.cloud_run", "category": "compute", "name": "Cloud Run"},
    "gke": {"shape": "mxgraph.gcp.google_kubernetes_engine", "category": "compute", "name": "GKE"},
    "vpc": {"shape": "mxgraph.gcp.vpc_network", "category": "networking", "name": "VPC Network"},
    "load_balancing": {"shape": "mxgraph.gcp.cloud_load_balancing", "category": "networking", "name": "Cloud Load Balancing"},
    "storage": {"shape": "mxgraph.gcp.cloud_storage", "category": "storage", "name": "Cloud Storage"},
    "sql": {"shape": "mxgraph.gcp.cloud_sql", "category": "database", "name": "Cloud SQL"},
    "firestore": {"shape": "mxgraph.gcp.firestore", "category": "database", "name": "Firestore"},
    "spanner": {"shape": "mxgraph.gcp.cloud_spanner", "category": "database", "name": "Cloud Spanner"},
    "bigquery": {"shape": "mxgraph.gcp.bigquery", "category": "analytics", "name": "BigQuery"},
    "vertex_ai": {"shape": "mxgraph.gcp.vertex_ai", "category": "ai_ml", "name": "Vertex AI"},
    "pubsub": {"shape": "mxgraph.gcp.pubsub", "category": "integration", "name": "Pub/Sub"},
    "secret_manager": {"shape": "mxgraph.gcp.secret_manager", "category": "security", "name": "Secret Manager"},
}


def search_icon(query: str, provider: str = "aws") -> Dict:
    """Search for icon by name."""
    query = query.lower().replace("-", "_").replace(" ", "_")

    if provider == "aws":
        icons = AWS_ICONS
    elif provider == "azure":
        icons = AZURE_ICONS
    elif provider == "gcp":
        icons = GCP_ICONS
    else:
        return {"error": f"Unknown provider: {provider}"}

    # Exact match
    if query in icons:
        return {"provider": provider, "key": query, **icons[query]}

    # Partial match
    matches = {k: v for k, v in icons.items() if query in k or query in v.get("name", "").lower()}

    if matches:
        return {"provider": provider, "matches": matches}

    return {"provider": provider, "matches": {}, "message": "No matches found"}


def get_full_style(icon_key: str, provider: str = "aws") -> Optional[str]:
    """Get complete style string for an AWS icon."""
    if provider != "aws":
        return None

    icon = AWS_ICONS.get(icon_key)
    if not icon:
        return None

    category = icon.get("category", "compute")
    colors = AWS_COLORS.get(category, AWS_COLORS["compute"])

    style = (
        f"shape=mxgraph.aws4.resourceIcon;resIcon={icon['resIcon']};"
        f"sketch=0;outlineConnect=0;fontColor=#232F3E;gradientDirection=north;"
        f"fillColor={colors['fill']};strokeColor=#ffffff;gradientColor={colors['gradient']}"
    )
    return style


def list_icons(provider: str = "aws") -> List[str]:
    """List all available icons for a provider."""
    if provider == "aws":
        return list(AWS_ICONS.keys())
    elif provider == "azure":
        return list(AZURE_ICONS.keys())
    elif provider == "gcp":
        return list(GCP_ICONS.keys())
    return []


def main():
    if len(sys.argv) < 2:
        print("Usage: icon_lookup.py <search_term> [provider]")
        print("       icon_lookup.py --list [provider]")
        print("\nProviders: aws, azure, gcp (default: aws)")
        sys.exit(1)

    if sys.argv[1] == "--list":
        provider = sys.argv[2] if len(sys.argv) > 2 else "aws"
        icons = list_icons(provider)
        print(json.dumps({"provider": provider, "icons": icons}, indent=2))
        return

    query = sys.argv[1]
    provider = sys.argv[2] if len(sys.argv) > 2 else "aws"

    result = search_icon(query, provider)

    # Add full style for AWS icons
    if provider == "aws" and "key" in result:
        result["full_style"] = get_full_style(result["key"])

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
