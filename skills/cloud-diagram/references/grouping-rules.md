# Grouping Rules

Hierarchical grouping rules for cloud architecture diagrams.

## AWS Group Hierarchy

```
AWS Cloud
└── Region (optional)
    └── VPC
        └── Availability Zone (optional)
            ├── Public Subnet
            └── Private Subnet
                └── Security Group (optional)
                    └── Auto Scaling Group (optional)
```

### Group Drawing Order
1. AWS Cloud boundary (outermost)
2. Region frame (if multi-region)
3. VPC frame
4. Availability Zone frame
5. Subnet frame
6. Security Group frame (optional)
7. Auto Scaling Group frame (optional)

### XML Template (Z-Order)

**CRITICAL**: XMLの記述順序 = 描画順序（上から下 = 背面から前面）

**IMPORTANT**: AWS Groupsは `shape=mxgraph.aws4.group` + `grIcon=mxgraph.aws4.group_*` を使用すること。
単なる点線の四角形ではなく、左上にアイコンが付いた公式スタイルを使用する。

```xml
<root>
  <mxCell id="0" />
  <mxCell id="1" parent="0" />

  <!-- 1. Edges (最背面) -->
  <mxCell id="edge_user_to_alb" edge="1" parent="1" ... />

  <!-- 2. AWS Cloud Group -->
  <mxCell id="group_aws_cloud" value="AWS Cloud" parent="1"
          style="points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_aws_cloud;strokeColor=#232F3E;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#232F3E;dashed=0;fontFamily=Noto Sans JP;" vertex="1">
    <mxGeometry x="100" y="50" width="1000" height="600" as="geometry" />
  </mxCell>

  <!-- 3. Region Group (parent=group_aws_cloud) -->
  <mxCell id="group_region" value="ap-northeast-1" parent="group_aws_cloud"
          style="points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_region;strokeColor=#147EBA;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#147EBA;dashed=1;fontFamily=Noto Sans JP;" vertex="1">
    <mxGeometry x="20" y="30" width="960" height="550" as="geometry" />
  </mxCell>

  <!-- 4. VPC Group (parent=group_region) -->
  <mxCell id="group_vpc" value="VPC" parent="group_region"
          style="points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_vpc;strokeColor=#248814;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#AAB7B8;dashed=0;fontFamily=Noto Sans JP;" vertex="1">
    <mxGeometry x="20" y="30" width="920" height="500" as="geometry" />
  </mxCell>

  <!-- 5. Resources (前面) -->
  <mxCell id="shape_lambda" value="Lambda" parent="1" ... vertex="1" />

  <!-- 6. Labels (最前面) -->
  <mxCell id="label_flow" value="1. Request" parent="1" ... vertex="1" />
</root>
```

### AWS Group Icons (grIcon)

| Group Type | grIcon Value | strokeColor |
|------------|--------------|-------------|
| AWS Cloud | `mxgraph.aws4.group_aws_cloud` | #232F3E |
| Region | `mxgraph.aws4.group_region` | #147EBA |
| VPC | `mxgraph.aws4.group_vpc` | #248814 |
| AZ | (use simple dashed rectangle) | #147EBA |
| Public Subnet | `mxgraph.aws4.group_security_group` | #248814, fillColor=#E9F3E6 |
| Private Subnet | `mxgraph.aws4.group_security_group` | #147EBA, fillColor=#E6F2F8 |
| Security Group | `mxgraph.aws4.group_security_group` | #DD344C |

### AWS Group Sizing

| Group | Min Width | Min Height | Padding |
|-------|-----------|------------|---------|
| AWS Cloud | 800 | 500 | 50 |
| Region | 700 | 400 | 40 |
| VPC | 600 | 350 | 40 |
| AZ | 280 | 300 | 30 |
| Subnet | 200 | 250 | 20 |

## Azure Group Hierarchy

```
Azure (Subscription)
└── Resource Group
    └── Virtual Network
        └── Subnet
            └── Availability Zone (optional)
```

### Azure Group Drawing Order
1. Subscription boundary
2. Resource Group frame
3. Virtual Network frame
4. Subnet frame
5. Availability Zone frame (optional)

## GCP Group Hierarchy

```
Google Cloud (Organization)
└── Project
    └── VPC Network
        └── Subnet (Regional)
            └── Zone (optional)
```

### GCP Group Drawing Order
1. Organization boundary (optional)
2. Project frame
3. VPC Network frame
4. Subnet frame
5. Zone frame (optional)

## Group Nesting Rules

### Rule 1: Outside-In Drawing
Draw outer groups first, then inner groups.

```
1. Draw Cloud boundary at (0, 0, 900, 600)
2. Draw VPC at (50, 80, 800, 470)
3. Draw AZ-1 at (70, 120, 350, 400)
4. Draw AZ-2 at (450, 120, 350, 400)
5. Draw Subnets inside AZs
```

### Rule 2: Label Position
Group labels at TOP-LEFT inside the frame.

```
+-- VPC (10.0.0.0/16) ------------------+
|                                       |
| +-- Public Subnet (10.0.1.0/24) ---+  |
| |                                  |  |
```

### Rule 3: Consistent Padding
Maintain consistent padding between nested groups.

```
Cloud → VPC:     50 px
VPC → AZ:        30 px
AZ → Subnet:     20 px
Subnet → Icon:   20 px
```

## Multi-AZ Pattern

### 2 Availability Zones
```
+-- VPC -----------------------------------------+
|                                               |
| +-- AZ-a (us-east-1a) --+  +-- AZ-b --------+ |
| | +-- Public Subnet --+ |  | +-- Public --+ | |
| | | [ALB]             | |  | | [ALB]      | | |
| | +-----------------+ | |  | +-----------+ | |
| | +-- Private ------+ |  | +-- Private --+ | |
| | | [EC2]           | |  | | [EC2]      | | |
| | +-----------------+ | |  | +-----------+ | |
| +--------------------+  +------------------+ |
+-------------------------------------------------+
```

### 3 Availability Zones
```
+-- VPC ----------------------------------------------------------+
| +-- AZ-a -------+  +-- AZ-b -------+  +-- AZ-c -------+        |
| | [Public]      |  | [Public]      |  | [Public]      |        |
| | [Private]     |  | [Private]     |  | [Private]     |        |
| +---------------+  +---------------+  +---------------+        |
+----------------------------------------------------------------+
```

## Services Outside Groups

### Services that stay OUTSIDE VPC
- Route 53
- CloudFront
- WAF
- S3 (most cases)
- DynamoDB (VPC endpoints optional)
- API Gateway (public)
- IAM
- CloudWatch

### Services that go INSIDE VPC
- EC2
- ECS/EKS (worker nodes)
- RDS
- ElastiCache
- Lambda (with VPC config)
- ALB/NLB
- NAT Gateway

## External Entities

### Position Rules
- **Users/Clients**: Left of Cloud boundary
- **Internet**: Top-left
- **On-Premises**: Left
- **External APIs**: Right of Cloud boundary

```
[Users]     +-- AWS Cloud ----------------------+
(x=20)      |                                   |
            | [CloudFront] → [ALB] → [Lambda]   |     [External API]
[Internet]  |                                   |     (x=950)
(x=20)      +-----------------------------------+
```

## Service Grouping by Function

### Ingestion Layer
```
[API Gateway] [CloudFront] [ALB]
```

### Compute Layer
```
[Lambda] [ECS] [EC2]
```

### Data Layer
```
[RDS] [DynamoDB] [ElastiCache]
```

### Integration Layer
```
[SQS] [SNS] [EventBridge]
```

### Monitoring Layer
```
[CloudWatch] [X-Ray] [CloudTrail]
```

## Frame Style Quick Reference

### AWS
| Group | strokeColor | dashed | fill |
|-------|-------------|--------|------|
| Cloud | #232F3E | yes | none |
| VPC | #8C4FFF | no | none |
| AZ | #007CBC | yes | none |
| Public Subnet | #248814 | no | #E6F2E6 |
| Private Subnet | #147EBA | no | #E6F2FF |

### Azure
| Group | strokeColor | dashed | fill |
|-------|-------------|--------|------|
| Subscription | #0078D4 | yes | none |
| Resource Group | #0078D4 | yes | none |
| VNet | #44C8F5 | no | none |
| Subnet | #0078D4 | no | #E6F7FF |

### GCP
| Group | strokeColor | dashed | fill |
|-------|-------------|--------|------|
| Project | #4285F4 | yes | none |
| VPC | #34A853 | no | none |
| Subnet | #34A853 | no | #E8F5E9 |
| Zone | #FBBC04 | yes | none |
