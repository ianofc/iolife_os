# Arquitetura Técnica — iolife_os

> **Versão:** `1.0.0` | **Stack Principal:** `Python`

## 1. Visão Topológica

```mermaid
flowchart TB
    USER["Usuário / Cliente / API"]
    subgraph CORE["iolife_os (Python)"]
        core["core (10 arq.)"]
        flow["flow (8 arq.)"]
        iolife_os["iolife_os (5 arq.)"]
        life["life (8 arq.)"]
        nexus["nexus (10 arq.)"]
        static["static (1 arq.)"]
        templates["templates (16 arq.)"]
    end
    USER --> core
    core --> flow
    flow --> iolife_os
    iolife_os --> life
    life --> nexus
    nexus --> static
    static --> templates
    subgraph INFRA["Dados, Mensageria & IA"]
        SQLITE["SQLite Local Store"]
    end
    templates -.-> SQLITE
```

## 2. Responsabilidade dos Módulos

### `core/`
- **Arquivos mapeados:** 10
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `core`

### `docs/`
- **Arquivos mapeados:** 2
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `docs`

### `flow/`
- **Arquivos mapeados:** 8
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `flow`

### `iolife_os/`
- **Arquivos mapeados:** 5
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `iolife_os`

### `life/`
- **Arquivos mapeados:** 8
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `life`

### `nexus/`
- **Arquivos mapeados:** 10
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `nexus`

### `static/`
- **Arquivos mapeados:** 1
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `static`

### `templates/`
- **Arquivos mapeados:** 16
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `templates`

## 3. Superfícies de Integração

- **Rotas HTTP mapeadas:** 0
- **Subcomandos CLI mapeados:** 0
- **Variáveis de ambiente detectadas:** 1

*Mantido pelo Agente CLIO (`Pantheon IO · penta-spec-cli`).*
