---
name: architecture-assessment
description: Avalie uma arquitetura existente e a arquitetura proporcionalmente necessária antes de mudanças estruturais ou novas soluções.
---

# O que mudaria se o volume dobrasse?

Imagine que os pedidos demoram mais no horário de pico. Antes de propor outro serviço, descubra onde a espera aumenta e quanto tempo o negócio aceita esperar.

## Como é hoje?

1. Substitua `<roteador>` pelo caminho do `tools/guardian.py` instalado. Execute `python <roteador> inspect --project .`. As pistas da inspeção precisam de confirmação. Elas não comprovam execução ou segurança.
2. Descreva a arquitetura atual (As-Is) com base no código, na configuração, nas integrações e nas decisões registradas.
3. Classifique separadamente complexidade (simples, intermediária ou robusta), criticidade (baixa, média, alta ou crítica) e maturidade observada.

## O que precisa mudar?

Defina metas, carga, restrições, riscos e critérios de aceitação para a arquitetura necessária (To-Be). Preencha um perfil com evidências verificáveis a partir de `project-template/guardian-profile.template.json`. Use os caminhos reais nos dois campos entre sinais de menor e maior.

```sh
python <roteador> assess --project . --profile <arquivo.json>
```

Se faltarem dados, informe `undetermined` e liste as lacunas. Não invente pontuações. Compare alternativas, proponha a mais simples que cumpra os requisitos e, se necessário, registre a decisão de arquitetura (ADR). Acione S03, S10, S13, S19 ou S20 só quando o problema exigir.
