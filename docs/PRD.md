---
title: Product Requirements Document (PRD) - Interactive Contents
type: prd
tags: [systems-engineering, interactive-contents, moodle, requirements]
created: 2026-06-12
status: drafting
---

# 📄 PRD: Conteúdos Interativos para Moodle

## 1. Visão Geral (Overview)
Desenvolvimento de uma estrutura padronizada para criação de conteúdos interativos leves (simulações e visualizações) integrados ao Moodle via *iframes*. O foco é fornecer uma experiência educacional rica em Sistemas Embarcados e IA, priorizando acessibilidade móvel e performance.

## 2. Requisitos de Usuário (User Needs)
- **UN-01 (Mobile First)**: O conteúdo deve ser perfeitamente legível e interativo em telas pequenas (smartphones).
- **UN-02 (Low Latency)**: Carregamento rápido em conexões 3G/4G.
- **UN-03 (Visual Alignment)**: Design consistente com a identidade visual do curso ([[docs/assets/design.png]]).

## 3. Requisitos Técnicos (Technical Requirements)
- **TR-01 (No-Scroll)**: As dimensões padrão não devem exigir rolagem interna no iframe em desktops.
- **TR-02 (Vanilla Stack)**: Preferência por HTML5, CSS3 e Vanilla JS para evitar sobrecarga de frameworks.
- **TR-03 (Deterministic Prompting)**: Estrutura de código que facilite a geração via Agentes de IA com resultados previsíveis.
- **TR-04 (Lightweight Simulations)**: Simulações de hardware (LEDs, displays, sensores) devem ser representações visuais/CSS, não emulações pesadas.

## 4. Escopo de Conteúdo
- **Módulo: Sistemas Embarcados**:
    - Simulações visuais de periféricos (GPIO, ADC, PWM).
    - Fluxogramas interativos.
- **Módulo: Inteligência Artificial**:
    - Visualizações de redes neurais simples.
    - Demonstradores de lógica fuzzy/classificação.

## 5. Restrições (Constraints)
- Integração via *iframe* (Cross-origin aware).
- Dependência mínima de bibliotecas externas (preferencialmente CDN ou inline se pequenas).

---
*Documento gerado sob o [[Protocolo Agêntico de SE]].*
