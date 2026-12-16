# GCP Icons for draw.io

Google Cloud Platform Icons style definitions for draw.io MCP.

## Overview

GCP icons are available in draw.io via:
- Built-in GCP Icons shape library (More Shapes → Networking → GCP Icons)
- Google Cloud Architecture Diagramming Tool exports

## Style Format

### GCP Icon Template
```
shape=mxgraph.gcp.{category}.{icon-name};
sketch=0;html=1;verticalAlign=top;fontSize=12;
```

## GCP Colors

| Category | Color | Usage |
|----------|-------|-------|
| Compute | #4285F4 | Blue - Compute Engine, Cloud Run |
| Storage | #EA4335 | Red - Cloud Storage |
| Networking | #34A853 | Green - VPC, Load Balancing |
| Data | #FBBC04 | Yellow - BigQuery, Dataflow |
| AI/ML | #4285F4 | Blue - Vertex AI |

## Icon Reference

### Compute

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Compute Engine | `compute_engine` | Compute Engine |
| Cloud Functions | `cloud_functions` | Cloud Functions |
| Cloud Run | `cloud_run` | Cloud Run |
| GKE | `google_kubernetes_engine` | Google Kubernetes Engine |
| App Engine | `app_engine` | App Engine |
| Cloud Build | `cloud_build` | Cloud Build |

### Networking

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| VPC Network | `vpc_network` | VPC Network |
| Cloud Load Balancing | `cloud_load_balancing` | Cloud Load Balancing |
| Cloud CDN | `cloud_cdn` | Cloud CDN |
| Cloud DNS | `cloud_dns` | Cloud DNS |
| Cloud NAT | `cloud_nat` | Cloud NAT |
| Cloud Armor | `cloud_armor` | Cloud Armor |
| Cloud Interconnect | `cloud_interconnect` | Cloud Interconnect |
| Cloud VPN | `cloud_vpn` | Cloud VPN |

### Storage

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Cloud Storage | `cloud_storage` | Cloud Storage |
| Filestore | `filestore` | Filestore |
| Persistent Disk | `persistent_disk` | Persistent Disk |

### Databases

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Cloud SQL | `cloud_sql` | Cloud SQL |
| Cloud Spanner | `cloud_spanner` | Cloud Spanner |
| Firestore | `firestore` | Firestore |
| Bigtable | `bigtable` | Cloud Bigtable |
| Memorystore | `memorystore` | Memorystore |
| AlloyDB | `alloydb` | AlloyDB |

### AI & Machine Learning

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Vertex AI | `vertex_ai` | Vertex AI |
| AI Platform | `ai_platform` | AI Platform |
| Vision AI | `vision_ai` | Cloud Vision AI |
| Natural Language | `natural_language` | Natural Language AI |
| Translation | `translation` | Cloud Translation |
| Speech-to-Text | `speech_to_text` | Speech-to-Text |
| Generative AI | `generative_ai` | Generative AI (Gemini) |

### Data Analytics

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| BigQuery | `bigquery` | BigQuery |
| Dataflow | `dataflow` | Dataflow |
| Dataproc | `dataproc` | Dataproc |
| Pub/Sub | `pubsub` | Pub/Sub |
| Data Fusion | `data_fusion` | Cloud Data Fusion |
| Looker | `looker` | Looker |
| Composer | `composer` | Cloud Composer |

### Integration & Messaging

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Pub/Sub | `pubsub` | Cloud Pub/Sub |
| Cloud Tasks | `cloud_tasks` | Cloud Tasks |
| Cloud Scheduler | `cloud_scheduler` | Cloud Scheduler |
| Eventarc | `eventarc` | Eventarc |
| Workflows | `workflows` | Workflows |
| API Gateway | `api_gateway` | API Gateway |

### Security & Identity

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| IAM | `iam` | Cloud IAM |
| Secret Manager | `secret_manager` | Secret Manager |
| KMS | `kms` | Cloud KMS |
| Security Command Center | `security_command_center` | Security Command Center |
| Binary Authorization | `binary_authorization` | Binary Authorization |

### Management & Operations

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Cloud Monitoring | `cloud_monitoring` | Cloud Monitoring |
| Cloud Logging | `cloud_logging` | Cloud Logging |
| Cloud Trace | `cloud_trace` | Cloud Trace |
| Error Reporting | `error_reporting` | Error Reporting |
| Deployment Manager | `deployment_manager` | Deployment Manager |

## Group Frame Styles

### Organization
```
fillColor=none;strokeColor=#4285F4;dashed=1;dashPattern=5 5;
verticalAlign=top;fontStyle=0;fontColor=#4285F4;fontSize=14;
whiteSpace=wrap;html=1;
```

### Project
```
fillColor=none;strokeColor=#4285F4;dashed=1;dashPattern=3 3;
verticalAlign=top;fontStyle=0;fontColor=#4285F4;fontSize=12;
whiteSpace=wrap;html=1;rounded=1;
```

### VPC Network
```
fillColor=none;strokeColor=#34A853;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#34A853;fontSize=12;
whiteSpace=wrap;html=1;
```

### Subnet (Region)
```
fillColor=#E8F5E9;strokeColor=#34A853;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#34A853;fontSize=11;
whiteSpace=wrap;html=1;
```

### Zone
```
fillColor=none;strokeColor=#FBBC04;dashed=1;dashPattern=3 3;
verticalAlign=top;fontStyle=0;fontColor=#FBBC04;fontSize=11;
whiteSpace=wrap;html=1;
```

## Edge Styles

### Standard Connection
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#4285F4;strokeWidth=2;
```

### Async/Event Connection
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#4285F4;strokeWidth=2;dashed=1;
```

### Data Flow
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#FBBC04;strokeWidth=3;
```

## Generic Icons

### Users
```
shape=mxgraph.gcp.user;
fillColor=#4285F4;strokeColor=#4285F4;
```

### Internet
```
shape=mxgraph.gcp.internet;
fillColor=#4285F4;strokeColor=#4285F4;
```

### On-Premises
```
shape=mxgraph.gcp.traditional_server;
fillColor=#5F6368;strokeColor=#5F6368;
```

### Mobile Client
```
shape=mxgraph.gcp.mobile_devices;
fillColor=#4285F4;strokeColor=#4285F4;
```
