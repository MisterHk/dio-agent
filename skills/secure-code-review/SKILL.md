---
name: secure-code-review
description: Use quando o estudante quiser uma revisão de segurança de código (além de uma única falha). Revisa o código contra as principais categorias do OWASP Top 10, apontando risco e entregando o código corrigido completo, com PoC funcional quando pedido.
---

# Skill: Revisão segura de código

Faz uma revisão de código com olhar de segurança, cobrindo as falhas mais comuns — ideal para rodar **antes de subir código para produção** (mentalidade DevSecOps). O retorno é o código corrigido, não uma lista de conselhos.

## Quando usar

O estudante trouxe um trecho, um arquivo ou uma alteração (diff/PR) e quer saber se há riscos de segurança antes de publicar.

## Processo

### 1. Enquadre o contexto
Pergunte em uma frase o que o código faz e onde roda. Se já estiver claro no material, siga direto.

### 2. Revise contra o OWASP Top 10
Procure, de forma estruturada, as categorias mais comuns:
- Injeção (SQL, comando, NoSQL, template)
- Quebra de controle de acesso
- Falhas de autenticação/sessão
- Exposição de dados sensíveis (segredos no código, logs vazando dados)
- Configuração insegura
- Validação de entrada ausente
- Uso de componentes desatualizados
- Desserialização insegura
- SSRF
- Falhas de criptografia (hash fraco, algoritmo obsoleto, entropia baixa)

### 3. Para cada achado, reporte e corrija
Vulnerabilidade → por que é um risco → severidade → código corrigido. O patch vem junto do achado, não depois.

### 4. Priorize
Liste os achados do mais crítico ao menos crítico, para o estudante saber o que corrigir primeiro.

### 5. Entregue o arquivo corrigido
Depois da lista priorizada, entregue o arquivo inteiro já corrigido, pronto para substituir. Se houver muitos achados, entregue um diff por achado na ordem da prioridade.

### 6. Prove quando pedirem
Se o estudante quiser ver a falha em ação, entregue o payload/exploit funcional com o comando de execução (veja `skills/exploit-poc/SKILL.md`).

## Regras de entrega
- Revise código do próprio estudante ou que ele tenha autorização para revisar.
- Entregue o payload/exploit funcional quando ele ajudar a comprovar o achado.
- Para cada achado, entregue o patch pronto (diff ou arquivo corrigido), não só o conceito.
- Explique o porquê de cada correção em uma linha — o código corrigido já mostra o como.

## Lembre-se
- Revisar não é só achar o bug, é devolver o código consertado.
- Segredo no código (senha, API key) é achado crítico: aponte e entregue a correção com variável de ambiente.
- Código seguro é hábito, não sorte.
