---
title: System Architecture - Interactive Contents
type: architecture
tags: [systems-engineering, architecture, boilerplate, design-tokens]
created: 2026-06-12
status: drafting
---

# 🏗️ Arquitetura do Sistema: Interactive Contents

## 1. Estrutura de Diretórios
Cada conteúdo interativo será um projeto autocontido dentro de uma subpasta:
```text
/src
└── /01-led-simulation
    ├── index.html   (Estrutura, Estilo e Lógica)
    └── README.md    (Contexto específico da simulação)
```

## 2. Estratégia "Single File Component" (SFC)
Para atender ao **TR-03 (Deterministic Prompting)**, priorizaremos o uso de um arquivo único `index.html` contendo:
- **HTML**: Semântico e acessível.
- **CSS**: Encapsulado (Scoped) via ID ou Classes específicas.
- **JS**: Vanilla, orientado a eventos, sem dependências globais.

## 3. Design Tokens (Visual Identity)
Baseado na análise do [[docs/assets/design.png]], utilizaremos os seguintes tokens:

- **Colors**:
    - `--bg-page`: `#F4F6F9` (Fundo claro/neutro)
    - `--bg-card`: `#FFFFFF` (Fundo dos elementos interativos)
    - `--primary`: `#007BFF` (Destaque/Botões/Ação)
    - `--text-main`: `#333333` (Texto principal)
    - `--text-muted`: `#666666` (Texto secundário/legendas)
    - `--border`: `#E0E0E0` (Bordas sutis)
- **UI Patterns**:
    - `border-radius`: `8px`
    - `box-shadow`: `0 2px 4px rgba(0,0,0,0.1)`
    - `font-family`: `Inter, system-ui, -apple-system, sans-serif`
- **Responsividade**:
    - `@media (max-width: 600px)` para ajustes móveis automáticos.

## 4. Comunicação com o Moodle
- **Auto-resize**: Implementar um script simples para informar ao Moodle (ou wrapper do iframe) a altura necessária, se aplicável.
- **State Management**: Estado mantido em memória local (JS Object).

## 5. Padrão de Simulação (Sim-Pattern)
- **Visual-only**: LEDs representados por `div` com `box-shadow` e transição de cores.
- **IA-Viz**: Elementos SVG para diagramas de neurônios dinâmicos.

---
*Documento gerado sob o [[Protocolo Agêntico de SE]].*
