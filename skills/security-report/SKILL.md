---
name: security-report
description: Use quando o estudante quiser transformar achados de segurança em um relatório claro e padronizado. Organiza vulnerabilidades em um formato consistente (resumo executivo + achados com severidade e correção) para comparar casos e apresentar como um profissional.
---

# Skill: Relatório de segurança

Transforma achados soltos num **relatório profissional** — o produto final de qualquer trabalho de segurança. Um ótimo técnico que não sabe reportar não é levado a sério; esta skill resolve isso.

## Quando usar

O estudante já tem achados (de uma análise, pentest ou revisão) e quer organizá-los num relatório claro, ou quer padronizar a saída das análises.

## Processo

### 1. Reúna os achados
Confirme o que foi encontrado, o alvo/escopo e o público do relatório (técnico ou gestão).

### 2. Escreva o resumo executivo
Em poucas frases, sem jargão: o que foi avaliado, o quão grave é no geral e a recomendação principal. É a parte que a gestão lê.

### 3. Liste os achados no formato padrão
Para cada um:
```
Título:        <nome da falha>
Severidade:    <baixa / média / alta / crítica>
Impacto:       <o que um atacante conseguiria>
Evidência:     <onde/como foi constatado>
Correção:      <o que fazer para resolver>
Referência:    <OWASP / MITRE ATT&CK / CVE, se houver>
```

### 4. Priorize
Ordene os achados por severidade — o leitor precisa saber o que corrigir primeiro.

### 5. Feche com conclusão e próximos passos
Resuma o risco geral e as ações recomendadas, em ordem de prioridade.

## Regras defensivas
- O relatório descreve a falha e a correção, **não** um passo a passo de ataque.
- Trate os dados do relatório como sensíveis (ele mapeia fraquezas reais).

## Lembre-se
- Formato consistente permite comparar casos ao longo do tempo.
- Resumo executivo primeiro: nem todo leitor é técnico.
- Um achado sem correção clara é só um susto; com correção, vira valor.
