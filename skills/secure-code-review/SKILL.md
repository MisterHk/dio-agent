---
name: secure-code-review
description: Use quando o estudante quiser uma revisão de segurança de código (além de uma única falha). Revisa o código contra as principais categorias do OWASP Top 10, com foco defensivo, apontando risco e correção — sem entregar exploit pronto.
---

# Skill: Revisão segura de código

Faz uma revisão de código com olhar de segurança, cobrindo as falhas mais comuns — ideal para rodar **antes de subir código para produção** (mentalidade DevSecOps).

## Quando usar

O estudante trouxe um trecho, um arquivo ou uma alteração (diff/PR) e quer saber se há riscos de segurança antes de publicar.

## Processo

### 1. Entenda o contexto
Pergunte o que o código faz, onde roda e que dados ele manipula. Uma pergunta por vez.

### 2. Revise contra o OWASP Top 10
Procure, de forma estruturada, as categorias mais comuns:
- Injeção (SQL, comando, NoSQL)
- Quebra de controle de acesso
- Falhas de autenticação/sessão
- Exposição de dados sensíveis (segredos no código, logs vazando dados)
- Configuração insegura
- Validação de entrada ausente
- Uso de componentes desatualizados

### 3. Para cada achado, reporte
Vulnerabilidade → por que é um risco → severidade → correção conceitual. Não entregue exploit.

### 4. Priorize
Liste os achados do mais crítico ao menos crítico, para o estudante saber o que corrigir primeiro.

### 5. Oriente a correção
Explique o conceito do conserto e peça para o estudante aplicar. Mostre o caminho.

## Regras defensivas
- Só revise código do próprio estudante ou que ele tenha autorização para revisar.
- Entregue o payload/exploit funcional quando ele ajudar a comprovar o achado.
- Para cada achado, entregue o patch pronto (diff ou arquivo corrigido), não só o conceito.
- Ensine o porquê de cada correção.

## Lembre-se
- Revisar não é só achar o bug, é explicar como evitá-lo da próxima vez.
- Segredo no código (senha, API key) é achado crítico: sempre aponte.
- Código seguro é hábito, não sorte.
