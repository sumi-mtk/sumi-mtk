# Color Schemes

Standardized color palettes for cloud architecture diagrams.

## AWS Official Colors

### Service Category Colors

| Category | fillColor | gradientColor | Hex Preview |
|----------|-----------|---------------|-------------|
| Compute | #ED7100 | #F78E04 | Orange |
| Storage | #7AA116 | #89B527 | Green |
| Database | #3334B9 | #4455CE | Blue-Purple |
| Networking | #8C4FFF | #A166FF | Purple |
| Security | #DD344C | #EB5765 | Red |
| App Integration | #E7157B | #F0478F | Pink |
| Management | #E7157B | #F0478F | Pink |
| AI/ML | #01A88D | #1DBF9F | Teal |
| Analytics | #8C4FFF | #A166FF | Purple |
| Containers | #ED7100 | #F78E04 | Orange |
| Developer Tools | #E7157B | #F0478F | Pink |

### AWS Base Colors

| Element | Color | Usage |
|---------|-------|-------|
| Font | #232F3E | Dark gray - text |
| Stroke (icons) | #FFFFFF | White - icon borders |
| Stroke (groups) | #232F3E | Dark gray - cloud boundary |
| Background | #FFFFFF | White - canvas |

### AWS Group Colors

| Group | Stroke | Fill |
|-------|--------|------|
| Cloud | #232F3E | none |
| Region | #147EBA | none |
| VPC | #8C4FFF | none |
| AZ | #007CBC | none |
| Public Subnet | #248814 | #E6F2E6 |
| Private Subnet | #147EBA | #E6F2FF |
| Security Group | #DD344C | none |
| Auto Scaling | #ED7100 | none |

## Azure Official Colors

### Primary Palette

| Element | Color | Usage |
|---------|-------|-------|
| Azure Blue | #0078D4 | Primary brand color |
| Azure Cyan | #44C8F5 | Networking |
| Azure Purple | #5C2D91 | Security |
| Azure Dark | #243A5E | Text, borders |

### Service Category Colors

| Category | Color |
|----------|-------|
| Compute | #0078D4 |
| Networking | #44C8F5 |
| Storage | #0078D4 |
| Database | #0078D4 |
| AI/ML | #0078D4 |
| Security | #5C2D91 |
| Integration | #0078D4 |

### Azure Group Colors

| Group | Stroke | Fill |
|-------|--------|------|
| Subscription | #0078D4 | none |
| Resource Group | #0078D4 | none |
| VNet | #44C8F5 | none |
| Subnet | #0078D4 | #E6F7FF |
| AZ | #5C2D91 | none |

## GCP Official Colors

### Primary Palette

| Element | Color | Name |
|---------|-------|------|
| Blue | #4285F4 | Google Blue |
| Red | #EA4335 | Google Red |
| Yellow | #FBBC04 | Google Yellow |
| Green | #34A853 | Google Green |
| Gray | #5F6368 | Text/Neutral |

### Service Category Colors

| Category | Color |
|----------|-------|
| Compute | #4285F4 |
| Storage | #EA4335 |
| Database | #4285F4 |
| Networking | #34A853 |
| Data Analytics | #FBBC04 |
| AI/ML | #4285F4 |
| Security | #5F6368 |

### GCP Group Colors

| Group | Stroke | Fill |
|-------|--------|------|
| Organization | #4285F4 | none |
| Project | #4285F4 | none |
| VPC | #34A853 | none |
| Subnet | #34A853 | #E8F5E9 |
| Zone | #FBBC04 | none |

## Edge (Connection) Colors

### By Connection Type

| Type | Color | Style |
|------|-------|-------|
| Synchronous | #232F3E | solid |
| Asynchronous | #232F3E | dashed |
| Data Flow | #232F3E | solid, thick |
| Config/Mgmt | #AAAAAA | dashed, thin |

### By Environment (AWS)

| Environment | Color | Usage |
|-------------|-------|-------|
| Production | #4CAF50 | Green - main prod flow |
| Preview/Staging | #FF9800 | Orange - staging |
| Development | #2196F3 | Blue - dev |
| Configuration | #AAAAAA | Gray - config links |

### By Data Type

| Data Type | Color |
|-----------|-------|
| HTTP/HTTPS | #4285F4 |
| Database | #3334B9 |
| File/Storage | #7AA116 |
| Event/Message | #E7157B |
| Monitoring | #AAAAAA |

## Multi-Cloud Differentiation

When showing multiple clouds in one diagram:

| Cloud | Border Style | Accent Color |
|-------|--------------|--------------|
| AWS | Dashed, dark gray | #FF9900 (AWS Orange) |
| Azure | Dashed, blue | #0078D4 (Azure Blue) |
| GCP | Dashed, blue | #4285F4 (Google Blue) |

## Accessibility Considerations

### Color Contrast Ratios
- Text on white: Use #232F3E (minimum 4.5:1 ratio)
- Icons: Use white stroke on colored fill
- Groups: Sufficient contrast between nested levels

### Color Blind Safe Alternatives
When color alone conveys meaning, add:
- Different line styles (solid, dashed, dotted)
- Labels or icons
- Patterns for filled areas

## Quick Reference Table

### AWS Category to Color
```python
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
}
```

### Azure Single Color
```python
AZURE_COLORS = {
    "primary": "#0078D4",
    "networking": "#44C8F5",
    "security": "#5C2D91",
}
```

### GCP Four Colors
```python
GCP_COLORS = {
    "blue": "#4285F4",
    "red": "#EA4335",
    "yellow": "#FBBC04",
    "green": "#34A853",
}
```
