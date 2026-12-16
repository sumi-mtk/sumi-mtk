# Azure Icons for draw.io

Azure Architecture Icons style definitions for draw.io MCP.

## Overview

Azure icons can be loaded from:
- Built-in draw.io Azure shape library (More Shapes → Networking → Azure)
- Custom library: [github.com/dwarfered/azure-architecture-icons-for-drawio](https://github.com/dwarfered/azure-architecture-icons-for-drawio)

## Style Format

### Azure Icon Template
```
shape=mxgraph.azure.{category}.{icon-name};
aspect=fixed;html=1;points=[];align=center;
verticalAlign=top;fontSize=12;
```

## Azure Colors

| Element | Color | Usage |
|---------|-------|-------|
| Primary | #0078D4 | Azure Blue - main services |
| Networking | #44C8F5 | VNet, Load Balancer |
| Security | #5C2D91 | Key Vault, Security Center |
| Data | #0078D4 | SQL, Cosmos DB |

## Icon Reference

### Compute

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Virtual Machine | `virtual_machine` | Azure VM |
| App Service | `app_services` | Azure App Service |
| Functions | `function_apps` | Azure Functions |
| Container Apps | `container_apps` | Container Apps |
| AKS | `kubernetes_services` | Azure Kubernetes Service |
| Container Instances | `container_instances` | Container Instances |
| Virtual Machine Scale Sets | `vm_scale_sets` | VM Scale Sets |

### Networking

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Virtual Network | `virtual_network` | Azure VNet |
| Load Balancer | `load_balancer` | Azure Load Balancer |
| Application Gateway | `application_gateway` | Application Gateway |
| Front Door | `front_door` | Azure Front Door |
| DNS Zone | `dns_zones` | Azure DNS |
| VPN Gateway | `vpn_gateway` | VPN Gateway |
| ExpressRoute | `expressroute` | ExpressRoute |
| Traffic Manager | `traffic_manager` | Traffic Manager |
| Firewall | `firewall` | Azure Firewall |
| CDN | `cdn_profiles` | Azure CDN |
| Private Link | `private_link` | Private Link |

### Storage

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Storage Account | `storage_accounts` | Storage Account |
| Blob Storage | `blob_storage` | Blob Storage |
| File Storage | `file_storage` | Azure Files |
| Queue Storage | `queue_storage` | Queue Storage |
| Table Storage | `table_storage` | Table Storage |
| Data Lake | `data_lake` | Data Lake Storage |
| Managed Disks | `managed_disks` | Managed Disks |

### Databases

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| SQL Database | `sql_database` | Azure SQL Database |
| Cosmos DB | `cosmos_db` | Azure Cosmos DB |
| SQL Managed Instance | `sql_mi` | SQL Managed Instance |
| PostgreSQL | `postgresql` | Azure PostgreSQL |
| MySQL | `mysql` | Azure MySQL |
| Redis Cache | `redis_cache` | Azure Cache for Redis |
| Synapse | `synapse` | Azure Synapse |

### AI & Machine Learning

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| AI Foundry | `ai_foundry` | Azure AI Foundry |
| OpenAI Service | `azure_openai` | Azure OpenAI Service |
| Cognitive Services | `cognitive_services` | Cognitive Services |
| Machine Learning | `machine_learning` | Azure ML |
| Bot Service | `bot_service` | Azure Bot Service |
| AI Search | `ai_search` | Azure AI Search |

### Integration

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Service Bus | `service_bus` | Azure Service Bus |
| Event Grid | `event_grid` | Event Grid |
| Event Hubs | `event_hubs` | Event Hubs |
| Logic Apps | `logic_apps` | Logic Apps |
| API Management | `api_management` | API Management |

### Security & Identity

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| Entra ID | `entra_id` | Microsoft Entra ID |
| Key Vault | `key_vault` | Azure Key Vault |
| Security Center | `security_center` | Microsoft Defender |
| Sentinel | `sentinel` | Microsoft Sentinel |
| DDoS Protection | `ddos_protection` | DDoS Protection |

### DevOps & Management

| Service | Shape Name | Display Name |
|---------|------------|--------------|
| DevOps | `devops` | Azure DevOps |
| Monitor | `monitor` | Azure Monitor |
| Application Insights | `application_insights` | App Insights |
| Log Analytics | `log_analytics` | Log Analytics |
| Automation | `automation` | Automation |
| Policy | `policy` | Azure Policy |

## Group Frame Styles

### Subscription
```
fillColor=none;strokeColor=#0078D4;dashed=1;dashPattern=5 5;
verticalAlign=top;fontStyle=0;fontColor=#0078D4;fontSize=14;
whiteSpace=wrap;html=1;rounded=1;
```

### Resource Group
```
fillColor=none;strokeColor=#0078D4;dashed=1;dashPattern=3 3;
verticalAlign=top;fontStyle=0;fontColor=#0078D4;fontSize=12;
whiteSpace=wrap;html=1;rounded=1;
```

### Virtual Network
```
fillColor=none;strokeColor=#44C8F5;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#44C8F5;fontSize=12;
whiteSpace=wrap;html=1;rounded=0;
```

### Subnet
```
fillColor=#E6F7FF;strokeColor=#0078D4;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#0078D4;fontSize=11;
whiteSpace=wrap;html=1;
```

### Availability Zone
```
fillColor=none;strokeColor=#5C2D91;dashed=1;dashPattern=3 3;
verticalAlign=top;fontStyle=0;fontColor=#5C2D91;fontSize=11;
whiteSpace=wrap;html=1;
```

## Edge Styles

### Standard Connection
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#0078D4;strokeWidth=2;
```

### Async/Event Connection
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#0078D4;strokeWidth=2;dashed=1;
```

## Generic Icons

### Users
```
shape=mxgraph.azure.user;
fillColor=#0078D4;strokeColor=#0078D4;
```

### Internet
```
shape=mxgraph.azure.internet;
fillColor=#0078D4;strokeColor=#0078D4;
```

### On-Premises
```
shape=mxgraph.azure.enterprise;
fillColor=#0078D4;strokeColor=#0078D4;
```
