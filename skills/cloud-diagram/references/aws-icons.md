# AWS Icons for draw.io

AWS Architecture Icons (AWS19) style definitions for draw.io MCP.

## Style Format

### Resource Icon Template
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;
fillColor={fill};strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;
verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;
shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.{icon-name};
```

## Category Colors

| Category | fillColor | Services |
|----------|-----------|----------|
| Compute | #ED7100 | EC2, Lambda, ECS, Fargate |
| Storage | #7AA116 | S3, EFS, EBS |
| Database | #C925D1 | RDS, DynamoDB, Aurora, ElastiCache |
| Networking | #8C4FFF | VPC, ALB, CloudFront, API Gateway, Route 53 |
| Security | #DD344C | IAM, KMS, WAF, Secrets Manager, Cognito |
| App Integration | #E7157B | SQS, SNS, EventBridge, Step Functions |
| Management | #E7157B | CloudWatch, CloudFormation, Systems Manager |
| AI/ML | #01A88D | Bedrock, SageMaker, Comprehend, Rekognition |
| Analytics | #8C4FFF | Athena, Kinesis, Glue, EMR, Redshift |
| Containers | #ED7100 | ECS, EKS, ECR, Fargate |

## AWS Brand Color Names (Release 16+)

Official color names from AWS Architecture Icons Release 16 (2023.04.28):

| Brand Name | Hex Code | Category |
|------------|----------|----------|
| Smile | #ED7100 | Compute, Containers |
| Endor | #7AA116 | Storage |
| Orbit | #01A88D | AI/ML |
| Galaxy | #8C4FFF | Analytics, Networking |
| Nebula | #C925D1 | Database, Developer Tools |
| Cosmos | #E7157B | App Integration, Management |
| Mars | #DD344C | Security |
| Squid | #232F3E | General Resources |

## Icon Reference

### Compute (#ED7100)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| EC2 | `mxgraph.aws4.ec2` | Amazon EC2 |
| Lambda | `mxgraph.aws4.lambda` | AWS Lambda |
| ECS | `mxgraph.aws4.ecs` | Amazon ECS |
| EKS | `mxgraph.aws4.eks` | Amazon EKS |
| Fargate | `mxgraph.aws4.fargate` | AWS Fargate |
| Batch | `mxgraph.aws4.batch` | AWS Batch |
| Lightsail | `mxgraph.aws4.lightsail` | Amazon Lightsail |
| App Runner | `mxgraph.aws4.app_runner` | AWS App Runner |

### Networking (#8C4FFF)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| VPC | `mxgraph.aws4.vpc` | Amazon VPC |
| CloudFront | `mxgraph.aws4.cloudfront` | Amazon CloudFront |
| Route 53 | `mxgraph.aws4.route_53` | Amazon Route 53 |
| API Gateway | `mxgraph.aws4.api_gateway` | Amazon API Gateway |
| ALB/ELB | `mxgraph.aws4.elastic_load_balancing` | Elastic Load Balancing |
| Direct Connect | `mxgraph.aws4.direct_connect` | AWS Direct Connect |
| Transit Gateway | `mxgraph.aws4.transit_gateway` | AWS Transit Gateway |
| NAT Gateway | `mxgraph.aws4.nat_gateway` | NAT Gateway |
| Internet Gateway | `mxgraph.aws4.internet_gateway` | Internet Gateway |
| VPC Peering | `mxgraph.aws4.vpc_peering` | VPC Peering |
| PrivateLink | `mxgraph.aws4.privatelink` | AWS PrivateLink |
| Global Accelerator | `mxgraph.aws4.global_accelerator` | AWS Global Accelerator |

### Storage (#7AA116)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| S3 | `mxgraph.aws4.s3` | Amazon S3 |
| EFS | `mxgraph.aws4.efs_standard` | Amazon EFS |
| EBS | `mxgraph.aws4.ebs` | Amazon EBS |
| FSx | `mxgraph.aws4.fsx` | Amazon FSx |
| S3 Glacier | `mxgraph.aws4.glacier` | S3 Glacier |
| Storage Gateway | `mxgraph.aws4.storage_gateway` | AWS Storage Gateway |
| Backup | `mxgraph.aws4.backup` | AWS Backup |

### Database (#C925D1)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| RDS | `mxgraph.aws4.rds` | Amazon RDS |
| Aurora | `mxgraph.aws4.aurora` | Amazon Aurora |
| DynamoDB | `mxgraph.aws4.dynamodb` | Amazon DynamoDB |
| ElastiCache | `mxgraph.aws4.elasticache` | Amazon ElastiCache |
| Redshift | `mxgraph.aws4.redshift` | Amazon Redshift |
| Neptune | `mxgraph.aws4.neptune` | Amazon Neptune |
| DocumentDB | `mxgraph.aws4.documentdb` | Amazon DocumentDB |
| MemoryDB | `mxgraph.aws4.memorydb` | Amazon MemoryDB |
| Timestream | `mxgraph.aws4.timestream` | Amazon Timestream |
| Keyspaces | `mxgraph.aws4.keyspaces` | Amazon Keyspaces |
| QLDB | `mxgraph.aws4.qldb` | Amazon QLDB |

### Security (#DD344C)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| IAM | `mxgraph.aws4.identity_and_access_management_iam` | AWS IAM |
| Cognito | `mxgraph.aws4.cognito` | Amazon Cognito |
| KMS | `mxgraph.aws4.key_management_service` | AWS KMS |
| Secrets Manager | `mxgraph.aws4.secrets_manager` | AWS Secrets Manager |
| WAF | `mxgraph.aws4.waf` | AWS WAF |
| Shield | `mxgraph.aws4.shield` | AWS Shield |
| GuardDuty | `mxgraph.aws4.guardduty` | Amazon GuardDuty |
| Inspector | `mxgraph.aws4.inspector` | Amazon Inspector |
| Security Hub | `mxgraph.aws4.security_hub` | AWS Security Hub |
| Certificate Manager | `mxgraph.aws4.certificate_manager` | AWS Certificate Manager |
| Firewall Manager | `mxgraph.aws4.firewall_manager` | AWS Firewall Manager |

### App Integration (#E7157B)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| SQS | `mxgraph.aws4.sqs` | Amazon SQS |
| SNS | `mxgraph.aws4.sns` | Amazon SNS |
| EventBridge | `mxgraph.aws4.eventbridge` | Amazon EventBridge |
| Step Functions | `mxgraph.aws4.step_functions` | AWS Step Functions |
| AppSync | `mxgraph.aws4.appsync` | AWS AppSync |
| MQ | `mxgraph.aws4.mq` | Amazon MQ |
| Kinesis | `mxgraph.aws4.kinesis` | Amazon Kinesis |

### AI/ML (#01A88D)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| Bedrock | `mxgraph.aws4.bedrock` | Amazon Bedrock |
| SageMaker | `mxgraph.aws4.sagemaker` | Amazon SageMaker |
| Comprehend | `mxgraph.aws4.comprehend` | Amazon Comprehend |
| Rekognition | `mxgraph.aws4.rekognition` | Amazon Rekognition |
| Polly | `mxgraph.aws4.polly` | Amazon Polly |
| Transcribe | `mxgraph.aws4.transcribe` | Amazon Transcribe |
| Translate | `mxgraph.aws4.translate` | Amazon Translate |
| Textract | `mxgraph.aws4.textract` | Amazon Textract |
| Lex | `mxgraph.aws4.lex` | Amazon Lex |
| Personalize | `mxgraph.aws4.personalize` | Amazon Personalize |
| Kendra | `mxgraph.aws4.kendra` | Amazon Kendra |
| Q Business | `mxgraph.aws4.q_business` | Amazon Q Business |

### Analytics (#8C4FFF)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| Athena | `mxgraph.aws4.athena` | Amazon Athena |
| Glue | `mxgraph.aws4.glue` | AWS Glue |
| EMR | `mxgraph.aws4.emr` | Amazon EMR |
| QuickSight | `mxgraph.aws4.quicksight` | Amazon QuickSight |
| Data Pipeline | `mxgraph.aws4.data_pipeline` | AWS Data Pipeline |
| Lake Formation | `mxgraph.aws4.lake_formation` | AWS Lake Formation |
| OpenSearch | `mxgraph.aws4.elasticsearch_service` | Amazon OpenSearch |

### Management (#E7157B)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| CloudWatch | `mxgraph.aws4.cloudwatch` | Amazon CloudWatch |
| CloudFormation | `mxgraph.aws4.cloudformation` | AWS CloudFormation |
| CloudTrail | `mxgraph.aws4.cloudtrail` | AWS CloudTrail |
| Config | `mxgraph.aws4.config` | AWS Config |
| Systems Manager | `mxgraph.aws4.systems_manager` | AWS Systems Manager |
| X-Ray | `mxgraph.aws4.xray` | AWS X-Ray |
| Organizations | `mxgraph.aws4.organizations` | AWS Organizations |
| Control Tower | `mxgraph.aws4.control_tower` | AWS Control Tower |

### Developer Tools (#E7157B)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| CodePipeline | `mxgraph.aws4.codepipeline` | AWS CodePipeline |
| CodeBuild | `mxgraph.aws4.codebuild` | AWS CodeBuild |
| CodeDeploy | `mxgraph.aws4.codedeploy` | AWS CodeDeploy |
| CodeCommit | `mxgraph.aws4.codecommit` | AWS CodeCommit |
| CodeArtifact | `mxgraph.aws4.codeartifact` | AWS CodeArtifact |

### Containers (#ED7100)

| Service | resIcon Value | Display Name |
|---------|---------------|--------------|
| ECR | `mxgraph.aws4.ecr` | Amazon ECR |
| ECS Service | `mxgraph.aws4.ecs_service` | ECS Service |
| ECS Task | `mxgraph.aws4.ecs_task` | ECS Task |
| EKS Cloud | `mxgraph.aws4.eks_cloud` | EKS Cluster |

## Group Frame Styles

### AWS Cloud Boundary
```
fillColor=none;strokeColor=#232F3E;dashed=1;dashPattern=5 5;
verticalAlign=top;fontStyle=0;fontColor=#232F3E;fontSize=14;
whiteSpace=wrap;html=1;
```

### Region
```
fillColor=none;strokeColor=#147EBA;dashed=1;dashPattern=5 5;
verticalAlign=top;fontStyle=0;fontColor=#147EBA;fontSize=12;
whiteSpace=wrap;html=1;
```

### VPC
```
fillColor=none;strokeColor=#8C4FFF;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#8C4FFF;fontSize=12;
whiteSpace=wrap;html=1;rounded=0;
```

### Availability Zone
```
fillColor=none;strokeColor=#007CBC;dashed=1;dashPattern=3 3;
verticalAlign=top;fontStyle=0;fontColor=#007CBC;fontSize=11;
whiteSpace=wrap;html=1;
```

### Public Subnet
```
fillColor=#E6F2E6;strokeColor=#248814;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#248814;fontSize=11;
whiteSpace=wrap;html=1;
```

### Private Subnet
```
fillColor=#E6F2FF;strokeColor=#147EBA;dashed=0;
verticalAlign=top;fontStyle=0;fontColor=#147EBA;fontSize=11;
whiteSpace=wrap;html=1;
```

### Security Group
```
fillColor=none;strokeColor=#DD344C;dashed=1;dashPattern=2 2;
verticalAlign=top;fontStyle=0;fontColor=#DD344C;fontSize=10;
whiteSpace=wrap;html=1;rounded=1;
```

### Auto Scaling Group
```
fillColor=none;strokeColor=#ED7100;dashed=1;dashPattern=4 4;
verticalAlign=top;fontStyle=0;fontColor=#ED7100;fontSize=11;
whiteSpace=wrap;html=1;
```

## Edge Styles

### Standard Connection (Synchronous)
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#232F3E;strokeWidth=2;
```

### Asynchronous Connection
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#232F3E;strokeWidth=2;dashed=1;
```

### Data Flow (High Volume)
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#232F3E;strokeWidth=4;
```

### Configuration/Management
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
jettySize=auto;html=1;strokeColor=#AAAAAA;strokeWidth=1;dashed=1;
```

## Icon Size

全Resource Iconは **78x78px** 固定。サイズによるヒエラルキーは使用しない。
重要度の差は矢印スタイル（strokeWidth, color, dashed）で表現する。

| 対象 | サイズ |
|------|--------|
| Resource Icon (全サービス) | 78 x 78 px |
| Generic Icon (Users, Internet等) | 78 x 78 px |

## Generic Icons

### Users/Clients
```
shape=mxgraph.aws4.users;
sketch=0;outlineConnect=0;fontColor=#232F3E;
fillColor=#232F3E;strokeColor=#232F3E;
```

### Internet
```
shape=mxgraph.aws4.internet;
sketch=0;outlineConnect=0;fontColor=#232F3E;
fillColor=#232F3E;strokeColor=#232F3E;
```

### On-Premises
```
shape=mxgraph.aws4.traditional_server;
sketch=0;outlineConnect=0;fontColor=#232F3E;
fillColor=#232F3E;strokeColor=#232F3E;
```

### Mobile Client
```
shape=mxgraph.aws4.mobile_client;
sketch=0;outlineConnect=0;fontColor=#232F3E;
fillColor=#232F3E;strokeColor=#232F3E;
```

## Complete Style Examples

### Lambda Function (Compute)
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=#ED7100;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.lambda;
```

### S3 Bucket (Storage)
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=#7AA116;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.s3;
```

### DynamoDB (Database)
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=#C925D1;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.dynamodb;
```

### API Gateway (Networking)
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=#8C4FFF;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.api_gateway;
```

### Bedrock (AI/ML)
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=#01A88D;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.bedrock;
```
