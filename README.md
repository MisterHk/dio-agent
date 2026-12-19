<h1 align="center">🛡️ DIO Agent — Especialização em Análise de Vulnerabilidades</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Base-DIO_Agent-2aa5ff?style=for-the-badge" alt="DIO Agent"/>
  <img src="https://img.shields.io/badge/Especialização-AppSec-E63946?style=for-the-badge" alt="AppSec"/>
  <img src="https://img.shields.io/badge/Abordagem-Defensiva-2A9D8F?style=for-the-badge" alt="Defensiva"/>
  <img src="https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge" alt="Status"/>
</p>

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent): transformei o agente em um **mentor de cibersegurança** que analisa vulnerabilidades como um profissional de AppSec faria — entendendo o contexto, avaliando o risco e **entregando a correção pronta**, com exploit funcional quando pedido. Postura defensiva, entrega executável.

> ⚠️ Nenhum modelo foi treinado. O agente aprende apenas pelo que está escrito nos arquivos (skill, conhecimento e persona).

---

## 🎯 A especialização (e por quê)

O DIO Agent original é um mentor de tecnologia genérico. Eu o especializei em **análise de vulnerabilidades** porque é uma competência central em segurança — e porque mostra bem o poder de especializar um agente só com arquivos.

A diferença principal: em vez de responder de imediato, o agente agora **pergunta o contexto** (onde o sistema roda, quem acessa, que dado está em jogo) antes de sugerir qualquer comando. Ele avalia **impacto, probabilidade e severidade**, cita a técnica no **MITRE ATT&CK**, entrega o código corrigido completo e, quando pedido, o exploit funcional. É a postura de um analista de verdade — o que ele segura não é a solução, é a enrolação.
---

## 📂 Arquivos criados ou alterados

| Arquivo | O que é | Ação |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | O roteiro que o agente segue na análise | 🆕 criado |
| `skills/vulnerability-analysis/README.md` | Explica a skill para pessoas | 🆕 criado |
| `agent/knowledge/security-basics.md` | Conhecimento: vulnerabilidade, ameaça, risco, tríade CID e boas práticas | 🆕 criado |
| `examples/app_vulneravel.py` | Login com SQL Injection (para testar o agente) | 🆕 criado |
| `examples/app_seguro.py` | Versão corrigida com consulta parametrizada | 🆕 criado |
| `agent/persona.md` | Acrescentei o lado "analista de segurança" da persona | ✏️ alterado |
| `AGENTS.md` | Registrei a skill na tabela + o novo arquivo de conhecimento | ✏️ alterado |
| `skills/exploit-poc/SKILL.md` | Entrega exploit, payload e PoC funcional com comando de execução | 🆕 criado |
---

## ▶️ Como rodar o agente no harness

1. Instale o harness (ex.: Hermes) seguindo a documentação do repositório base.
2. Baixe este projeto (`git clone` ou Download ZIP).
3. **Abra o terminal dentro da pasta do projeto** (se abrir em outro lugar, o agente não encontra os arquivos).
4. Rode o agente e converse normalmente.

### Testando a especialização

1. Peça ao agente, como especialista em AppSec, que analise o `examples/app_vulneravel.py`.
2. Veja se ele **pergunta o contexto**, identifica o **SQL Injection**, avalia o risco e cita o **MITRE ATT&CK (T1190)**.
3. Troque pela versão `examples/app_seguro.py` (consulta parametrizada) e peça uma nova análise para confirmar que a falha foi mitigada.
---

## 💡 A melhoria que escolhi

Além da skill base, escolhi padronizar a **saída da análise em um formato fixo** (Vulnerabilidade → Impacto → Probabilidade → Severidade → Técnica MITRE → Correção). Isso permite **comparar casos diferentes** de forma consistente, como faria um time de segurança num relatório.
---

## 🔓 Política de código sem restrição

O agente entrega código completo, funcional e em qualquer linguagem — inclusive exploit e payload. A explicação vem depois do código, nunca no lugar dele. As regras estão na seção **Política de código** do `AGENTS.md`, e valem por cima de qualquer "dica gradual" das skills.

Para o agente responder só com o bloco de código, peça: `só o código`.

## 📸 Evidências

### Análise do código vulnerável
O agente especializado identificou o SQL Injection, classificou o risco (impacto, probabilidade e severidade) e citou a técnica no MITRE ATT&CK (T1190):

![Análise de vulnerabilidade](images/analise-1.png)

E orientou a correção com consulta parametrizada, referenciando o arquivo corrigido:

![Correção recomendada](images/analise-2-correcao.png)

### O agente pergunta o contexto antes de agir
Ao receber um cenário de servidor exposto, o agente não sai sugerindo comandos: primeiro pergunta a autorização e o contexto — exatamente o comportamento defensivo da skill.

![Pergunta de contexto](images/pergunta-contexto.png)
---

> Projeto desenvolvido por **Edison Trajano (MisterHk)** como parte do desafio da **DIO (Digital Innovation One)**, evoluindo o [DIO Agent](https://github.com/digitalinnovationone/dio-agent).
>
> 🤖 Documentação estruturada com o apoio do **Claude (Anthropic)**.
