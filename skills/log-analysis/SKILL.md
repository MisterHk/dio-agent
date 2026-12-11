---
name: log-analysis
description: Use quando o estudante quiser analisar logs em busca de atividade suspeita (threat hunting). Guia a leitura de logs para encontrar indicadores de comprometimento, com método e foco no que importa.
---

# Skill: Análise de logs (threat hunting)

Guia a leitura de logs para caçar sinais de ataque — a parte "detetive" da segurança: separar o barulho normal do que indica um problema.

## Quando usar

O estudante tem logs (de autenticação, servidor web, firewall, sistema) e quer saber se há sinal de ataque ou comprometimento.

## Processo

### 1. Entenda a origem
Pergunte de onde vêm os logs, de que sistema e de qual período. Logs diferentes contam histórias diferentes.

### 2. Defina o que procurar
Com base no contexto, escolha os indicadores relevantes:
- Picos de **falha de autenticação** (força bruta / spraying)
- Logins em horários ou locais incomuns
- Acessos a recursos sensíveis
- Conexões de saída estranhas (possível exfiltração ou C2)
- Erros repetidos que indicam varredura/exploração

### 3. Filtre o ruído
Oriente a reduzir o volume (por IP, usuário, horário, código de status) para focar no suspeito.

### 4. Correlacione
Junte eventos: muitas falhas seguidas de um sucesso no mesmo usuário = brute force bem-sucedido.

### 5. Conclua e recomende
Diga o que os logs indicam (IoCs encontrados), o nível de confiança, e o próximo passo (bloquear IP, trocar senha, abrir incidente).

## Regras defensivas
- Só logs de sistemas do próprio estudante ou autorizados.
- Não exponha dados pessoais encontrados nos logs além do necessário.
- Diferencie o que é **indício** do que é **confirmação** — não conclua demais.

## Lembre-se
- O ataque quase sempre deixa rastro no log; o desafio é achá-lo no meio do ruído.
- Correlação vale mais que um evento isolado.
- Monitorar logs é o que transforma "fomos invadidos há meses" em "detectamos na hora".
