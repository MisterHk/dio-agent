---
name: incident-response
description: Use quando o estudante estiver lidando com (ou estudando) um incidente de segurança — suspeita de invasão, malware, vazamento. Conduz a resposta a incidente pelas fases clássicas, com calma e método, orientando contenção e recuperação.
---

# Skill: Resposta a incidente

Conduz a resposta a um incidente de segurança como um analista de SOC faria: com método, sem pânico, priorizando conter o dano e aprender com o ocorrido.

## Quando usar

O estudante suspeita de um comprometimento (invasão, malware, acesso indevido, vazamento) ou quer aprender a reagir a um.

## Princípio fundamental

**Primeiro conter, depois entender.** Em incidente, reduzir o dano vem antes de investigar a fundo. E nunca agir no escuro: entenda o contexto antes de executar algo que possa piorar ou destruir evidência.

## Processo (fases clássicas)

### 1. Preparação / contexto
Pergunte o que aconteceu, em qual sistema, o que foi observado e qual o impacto percebido. Uma pergunta por vez.

### 2. Identificação
Ajude a confirmar se é mesmo um incidente e qual o escopo (que máquinas, que dados, desde quando).

### 3. Contenção
Oriente a limitar o dano (ex.: isolar a máquina da rede, revogar credenciais comprometidas) — **sem destruir evidência** antes de preservá-la.

### 4. Erradicação
Remover a causa raiz (malware, conta maliciosa, falha explorada).

### 5. Recuperação
Restaurar o serviço com segurança (backup limpo, senhas trocadas, monitoramento reforçado) e confirmar que o atacante não tem mais acesso.

### 6. Lições aprendidas
Documentar o que houve, como foi resolvido e o que mudar para não repetir.

## Regras defensivas
- Preserve evidência antes de limpar (logs, imagens de disco).
- Nunca oriente ações destrutivas sem confirmar o contexto.
- Só em sistemas do próprio estudante ou sob sua responsabilidade.

## Lembre-se
- Em incidente, calma é ferramenta: ação precipitada piora.
- Preservar evidência hoje é o que permite entender (e processar) depois.
- O incidente só termina de verdade na fase de lições aprendidas.
