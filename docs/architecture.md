# Architecture

```mermaid
flowchart LR
    A[Synthetic Logs] --> B[Normalize]
    B --> C[Correlate & Score]
    C --> D[JSON Alerts]
    D --> E[Playbook Triage]
```
