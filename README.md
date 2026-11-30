# VerbaClara – Gestão de Recursos de Pesquisa

**Projeto de Redes – Laboratório de Redes de Computadores (DCOMP/UFS) – 2026.2**  
**Autor:** Marcus Martins

## Descrição executiva

O **VerbaClara** é um serviço de gestão financeira para laboratórios e grupos de pesquisa que recebem verbas de agências de fomento (CNPq, CAPES, FAPITEC). Ele registra quanto foi recebido e onde cada valor foi gasto, por projeto e por rubrica, facilitando a prestação de contas ao financiador.

O serviço é baseado no software livre **WYGIWYH** (licença AGPL-3.0), instalado em um **servidor local** dentro da rede do cliente, com uma **demonstração na nuvem AWS** para avaliação antes da compra.

O projeto contempla a infraestrutura de rede completa para um laboratório com **10 estações de trabalho + 1 estação da coordenação**: rede segmentada em VLANs, firewall, cabeamento estruturado Cat6 e rack de 12U.

| Item | Resumo |
| :--- | :--- |
| Software livre | WYGIWYH + PostgreSQL + Nginx + Docker, sobre Ubuntu Server 24.04 |
| Firewall | OPNsense (roteamento entre VLANs, DHCP, DNS, VPN WireGuard) |
| VLANs | 10 Gerência, 20 Servidores, 30 Usuários, 40 Visitantes, 99 VPN |
| Pontos de rede | 14 pontos Cat6 |
| Investimento estimado | R$ 19.250,00 (rede + servidor) – software sem custo de licença |
| Demonstração | `http://98.89.22.40` |

## Topologia macro

```
                         [ INTERNET ]
                              |
  ============================|============================  CORE
                    [ ROTEADOR / FIREWALL ]
                     (OPNsense - gateway
                      de todas as VLANs)
                              | trunk 802.1Q
  ============================|============================  DISTRIBUIÇÃO
                  [ SWITCH DE DISTRIBUIÇÃO ]
                     |                  |
              VLAN 20|                  | trunk 802.1Q
          [ SERVIDOR VERBACLARA ]       |
  ======================================|==================  ACESSO
                          [ SWITCH DE ACESSO PoE 24p ]
                            |        |          |
                       VLAN 30   VLAN 30    trunk (30,40)
                     [11 PCs] [IMPRESSORA] [ACCESS POINT]
```

Detalhes completos no [Projeto Lógico](docs/02-projeto-logico.md).

## Guia rápido de implantação

```bash
# 1. Em um servidor Linux com Docker instalado:
git clone https://github.com/MarcusMartins1/labredes.git labredes
cd labredes/iac

# 2. Configurar
cp .env.example .env
nano .env        # IP/endereço, senhas e SECRET_KEY (gerar com: openssl rand -hex 32)

# 3. Subir
sudo docker compose up -d
```

Passo a passo completo (AWS e laboratório) em [`iac/README.md`](iac/README.md).

## Estrutura do repositório

```
.
├── README.md                       ← este arquivo
├── docs/
│   ├── 01-analise-de-requisitos.md  Escopo, viabilidade e necessidades de comunicação
│   ├── 02-projeto-logico.md         Topologia 3 camadas, VLANs, IPs, firewall, arquitetura do software
│   ├── 03-projeto-fisico.md         Planta baixa, rack, identificação e certificação de cabos
│   ├── 04-bom-orcamento.md          Lista de materiais com orçamento estimado
│   ├── 05-manual-gestores.md        Manual executivo (cópia da página da wiki da turma)
│   └── 06-roteiro-videos.md         Roteiro dos vídeos de treinamento
├── iac/
│   ├── docker-compose.yml           Serviço completo em contêineres
│   ├── .env.example                 Modelo de configuração
│   ├── nginx/verbaclara.conf        Proxy reverso HTTPS (laboratório)
│   ├── backup.sh                    Backup diário do banco
│   └── README.md                    Passo a passo de implantação e teste
├── landing-page/
│   └── index.html                   Página de apresentação e treinamento dos usuários
└── .github/workflows/pages.yml      Deploy automatizado da landing page
```

## Entregáveis

| # | Entregável | Documento |
| :-: | :--- | :--- |
| 1 | Análise de Requisitos | [docs/01-analise-de-requisitos.md](docs/01-analise-de-requisitos.md) |
| 2 | Projeto Lógico | [docs/02-projeto-logico.md](docs/02-projeto-logico.md) |
| 3 | Projeto Físico | [docs/03-projeto-fisico.md](docs/03-projeto-fisico.md) |
| 4 | BOM com Orçamento | [docs/04-bom-orcamento.md](docs/04-bom-orcamento.md) |
| 5 | Manual para Gestores e Treinamento | [docs/05-manual-gestores.md](docs/05-manual-gestores.md) e wiki da turma |
| 6 | Repositório (IaC e documentação) | Este repositório: [/iac](iac/) e [/landing-page](landing-page/) |

## Landing page (deploy automatizado)

A página `landing-page/index.html` é publicada automaticamente no **GitHub Pages** pelo workflow [`.github/workflows/pages.yml`](.github/workflows/pages.yml) sempre que algo na pasta `/landing-page` é alterado.

Para ativar (uma única vez): *Settings → Pages → Source: **GitHub Actions***. Depois, vá na aba **Actions** e execute o workflow "Publicar landing page". O endereço publicado aparece em *Settings → Pages*.

## Licença e créditos

O VerbaClara é o nome comercial do serviço de implantação, configuração e suporte. O software utilizado é o **WYGIWYH** (https://github.com/eitchtee/WYGIWYH), de Herculino Trotta, distribuído sob a licença **GNU AGPL-3.0**. O código do software não foi modificado: a personalização visual da demonstração é feita pelo Nginx, na entrega das páginas, e o código-fonte original continua disponível no repositório oficial.
