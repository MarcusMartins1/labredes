# 1. Análise de Requisitos

> Metodologia: Top-Down Network Design (Oppenheimer) – fase de identificação das necessidades e objetivos do cliente.

## 1.1 Definição do escopo e objetivos

### Cliente
Laboratório de pesquisa universitário (grupo de pesquisa) que recebe recursos de agências de fomento (ex.: CNPq, CAPES, FAPITEC/SE) e de projetos com empresas. O laboratório conta com **10 estações de trabalho** na área comum, utilizadas por pesquisadores, bolsistas e pela secretaria, além de **1 estação na mesa da coordenação**.

### Problema
Hoje o controle dos gastos é feito em planilhas soltas e notas fiscais em papel. Na hora de prestar contas (a "devolutiva" ao financiador), a coordenação precisa reunir manualmente quanto foi recebido, onde cada valor foi gasto e em qual rubrica (material de consumo, equipamentos, diárias, serviços de terceiros). O processo é lento, sujeito a erros e os dados ficam espalhados em computadores pessoais.

### Objetivo geral
Implantar no laboratório o serviço **VerbaClara**, um sistema web de gestão financeira baseado em software livre, hospedado em um servidor local, junto com a infraestrutura de rede necessária para que as 10 estações o acessem de forma segura.

### Objetivos específicos
| # | Objetivo | Critério de aceite |
| :-: | :--- | :--- |
| O1 | Registrar todas as entradas (verbas recebidas) e saídas (gastos) por projeto e rubrica | Toda transação possui data, valor, conta, categoria e tag do projeto |
| O2 | Gerar relatórios para prestação de contas | Relatório mensal e anual por categoria gerado em menos de 1 minuto |
| O3 | Manter os dados financeiros dentro do laboratório | Banco de dados armazenado apenas no servidor local, com backup diário |
| O4 | Permitir acesso a partir das 10 estações e de notebooks via Wi-Fi | Sistema acessível pelo navegador em `https://verbaclara.lan` |
| O5 | Isolar o servidor e os equipamentos de rede dos usuários comuns | Segmentação em VLANs com regras de firewall (ver Projeto Lógico) |
| O6 | Disponibilizar uma demonstração na nuvem | Instância funcionando na AWS (Learner Lab) |

### Fora do escopo
- Integração automática com bancos ou com plataformas das agências de fomento.
- Emissão de notas fiscais.
- Substituição do sistema contábil oficial da universidade.

## 1.2 Estudo de viabilidade

### Viabilidade técnica
- O software escolhido é livre, roda em contêineres Docker e exige pouco hardware (funciona em um mini PC).
- Utiliza PostgreSQL, banco de dados livre e consolidado.
- A rede necessária é de pequeno porte (10 estações), com equipamentos comuns no mercado.
- **Conclusão: viável.**

### Viabilidade econômica
- **Custo de licenças: R$ 0,00** (todo o software é livre).
- Investimento em infraestrutura de rede e servidor: aproximadamente **R$ 19 mil** (ver [BOM](04-bom-orcamento.md)).
- Caso o laboratório já possua rede e computadores, o investimento mínimo cai para servidor + nobreak + HD de backup (cerca de R$ 7 mil).
- Os recursos podem ser incluídos na rubrica de "equipamentos e material permanente" de um projeto de pesquisa.
- **Conclusão: viável.**

### Viabilidade operacional
- Uso pelo navegador, sem instalar programas nas estações.
- Interface disponível em português.
- Treinamento de cerca de 1 hora, apoiado por vídeos curtos (ver [Manual](05-manual-gestores.md)).
- **Conclusão: viável.**

### Riscos identificados
| Risco | Probabilidade | Impacto | Mitigação |
| :--- | :-: | :-: | :--- |
| Falha de disco no servidor | Baixa | Alto | Backup diário em HD externo + cópia semanal fora do laboratório |
| Queda de energia | Média | Médio | Nobreak com autonomia mínima de 15 minutos e desligamento seguro |
| Acesso indevido aos dados | Média | Alto | VLANs, firewall, senhas individuais e HTTPS |
| Queda de internet | Média | Baixo | O sistema funciona na rede interna mesmo sem internet |

## 1.3 Necessidades de comunicação de dados

### Usuários e perfis
| Perfil | Quantidade | Uso do sistema | Local de acesso |
| :--- | :-: | :--- | :--- |
| Coordenador(a) | 1 | Consulta relatórios e aprova lançamentos | Estação da coordenação (PT13), notebook (Wi-Fi), acesso remoto via VPN |
| Secretaria / Gestão administrativa | 1 | Lança entradas e saídas, anexa comprovantes | Estação fixa |
| Pesquisadores / Bolsistas | 9 | Consultam saldo das rubricas dos seus projetos | Estações do laboratório |
| Equipe de TI (nossa empresa) | 1 | Manutenção e backup | VLAN de gerência / VPN |

### Aplicações que trafegam na rede
| Aplicação | Protocolo / Porta | Volume estimado | Criticidade |
| :--- | :--- | :--- | :-: |
| VerbaClara (sistema web) | HTTPS / TCP 443 | Baixo (< 1 Mbps por usuário) | Alta |
| Navegação web e e-mail | HTTP/HTTPS 80/443 | Médio | Média |
| Resolução de nomes | DNS / UDP 53 | Muito baixo | Alta |
| Impressão e digitalização de comprovantes | IPP 631 / SMB 445 | Baixo | Média |
| Gerência dos equipamentos | SSH 22 / HTTPS 443 | Muito baixo | Alta |
| Backup do servidor | Local (USB) | Diário, ~1 GB | Alta |
| Acesso remoto da coordenação | WireGuard / UDP 51820 | Baixo | Média |

### Requisitos de desempenho e disponibilidade
- **Largura de banda interna:** 1 Gbps por estação (cabeamento Cat6).
- **Link de internet:** mínimo de 100 Mbps (o sistema não depende de internet para funcionar).
- **Disponibilidade:** em horário de expediente (8h às 18h), dias úteis, com meta de 99%.
- **Tempo de resposta:** páginas do sistema devem abrir em menos de 2 segundos na rede interna.
- **Crescimento:** a rede deve suportar até 20 estações sem troca de equipamentos (o switch de acesso de 24 portas e a sub-rede /26 já preveem isso).

### Requisitos de segurança (Stallings)
- **Confidencialidade:** dados financeiros acessíveis apenas por usuários autenticados; tráfego criptografado (HTTPS).
- **Integridade:** banco de dados com backup diário e verificação de restauração mensal.
- **Disponibilidade:** nobreak, servidor dedicado e monitoramento.
- **Controle de acesso:** segmentação em VLANs e regras de firewall com política de "negar tudo por padrão".
