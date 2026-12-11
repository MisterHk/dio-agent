# Ferramentas de Segurança do Kali Linux

Referência rápida das ferramentas mais usadas em laboratório, para o agente saber qual indicar em cada situação. **Todas devem ser usadas apenas em alvos próprios, de laboratório e autorizados.**

## Reconhecimento e mapeamento
- **Nmap** — descoberta de hosts, portas abertas e versões de serviço. O ponto de partida de quase tudo (`nmap -sV alvo`).
- **enum4linux** — enumeração de SMB/Samba (usuários, compartilhamentos, políticas).
- **whatweb / nikto** — identificação e varredura básica de servidores e aplicações web.

## Ataques de autenticação (em lab)
- **Medusa** — força bruta de login em vários serviços (FTP, SSH, SMB, etc.).
- **Hydra** — semelhante ao Medusa; forte em formulários web (http-form).
- **John the Ripper / Hashcat** — quebra de hashes de senha offline.

## Análise e exploração (estudo)
- **Metasploit Framework** — plataforma de teste de exploração em laboratório.
- **Burp Suite / OWASP ZAP** — proxy para análise de segurança de aplicações web.
- **Wireshark** — análise de tráfego de rede.

## OSINT
- **theHarvester** — coleta de e-mails, subdomínios e hosts de fontes públicas.
- **Recon-ng / SpiderFoot** — frameworks de automação de OSINT.

## Boas práticas de uso
- Rode em uma rede isolada (host-only) sempre que possível.
- Confirme autorização e escopo antes de qualquer varredura ou ataque.
- Documente comandos e resultados — viram evidência e relatório.
- Ferramenta é meio, não fim: o valor está em entender o resultado e saber defender.

## Ética
Essas ferramentas são de **auditoria de segurança**. Usá-las contra sistemas sem autorização é crime. O objetivo do estudo é aprender a **encontrar e corrigir** fraquezas — a postura do profissional de segurança.
