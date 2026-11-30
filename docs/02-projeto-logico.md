# 2. Projeto Lógico (Logical Design Document)

> O projeto lógico traduz os requisitos em arquitetura de rede, de forma independente de marcas de equipamentos.

## 2.1 Diagrama de arquitetura em três camadas

Para um laboratório de 10 estações, a rede segue o modelo hierárquico de três camadas:

- **Core (núcleo):** roteador/firewall de borda. Faz a ligação com a internet, o roteamento entre VLANs, as regras de firewall, o DHCP, o DNS local e a VPN.
- **Distribuição:** switch gerenciável que concentra o servidor e o switch de acesso, aplicando as VLANs (trunk 802.1Q).
- **Acesso:** switch PoE de 24 portas que atende as estações de trabalho, a impressora e o access point Wi-Fi.

```mermaid
flowchart TB
    INET((Internet<br/>Operadora))
    VPN[Coordenação remota<br/>VPN WireGuard]

    subgraph CORE[Camada Core]
        FW[Roteador / Firewall<br/>OPNsense<br/>Roteamento entre VLANs]
    end

    subgraph DIST[Camada de Distribuição]
        SWD[Switch de Distribuição<br/>Gerenciável 8p Gigabit]
    end

    subgraph SRV[VLAN 20 - Servidores]
        SERVER[Servidor VerbaClara<br/>10.10.20.10]
    end

    subgraph ACC[Camada de Acesso]
        SWA[Switch de Acesso<br/>24p Gigabit PoE]
    end

    subgraph WORK[Área de Trabalho - VLAN 30]
        PC[10 Estações<br/>PT01 a PT10]
        PRN[Impressora<br/>Multifuncional]
    end

    AP[Access Point Wi-Fi<br/>VLAN 30 e 40]

    INET --- FW
    VPN -.-> FW
    FW ===|Trunk 802.1Q| SWD
    SWD --- SERVER
    SWD ===|Trunk 802.1Q| SWA
    SWA --- PC
    SWA --- PRN
    SWA ---|PoE + Trunk| AP
```

Versão em texto do mesmo diagrama:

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
                     [10 PCs] [IMPRESSORA] [ACCESS POINT]
  ---------------------------------------------------------
                   ÁREA DE TRABALHO DOS USUÁRIOS
```

O tráfego da área de trabalho fica restrito à camada de acesso. Qualquer comunicação com o servidor ou com a internet obrigatoriamente passa pelo firewall, onde são aplicadas as regras da seção 2.3.

## 2.2 Plano de endereçamento IP e VLANs

Faixa privada utilizada: `10.10.0.0/16` (IPv4) e `fd10:10::/48` (IPv6 ULA – endereços locais únicos).

### Matriz de VLANs e sub-redes
| VLAN | Nome | Sub-rede IPv4 | Gateway IPv4 | Sub-rede IPv6 | Hosts úteis | Uso |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- |
| 10 | GERENCIA | 10.10.10.0/28 | 10.10.10.1 | fd10:10:0:10::/64 | 14 | Acesso aos ativos de rede (switches, AP, firewall) |
| 20 | SERVIDORES | 10.10.20.0/28 | 10.10.20.1 | fd10:10:0:20::/64 | 14 | Servidor do VerbaClara (software livre) |
| 30 | USUARIOS | 10.10.30.0/26 | 10.10.30.1 | fd10:10:0:30::/64 | 62 | Estações de trabalho, impressora e Wi-Fi interno |
| 40 | VISITANTES | 10.10.40.0/24 | 10.10.40.1 | fd10:10:0:40::/64 | 254 | Wi-Fi para visitantes (somente internet) |
| 99 | VPN | 10.10.99.0/28 | 10.10.99.1 | – | 14 | Acesso remoto da coordenação (WireGuard) |

> A VLAN de usuários usa /26 (62 hosts) para atender as 10 estações atuais com folga para crescimento até 20 estações, mais notebooks no Wi-Fi.

### Tabela de endereços fixos
| Equipamento | VLAN | IPv4 | IPv6 | Nome DNS |
| :--- | :-: | :--- | :--- | :--- |
| Firewall OPNsense (interface gerência) | 10 | 10.10.10.1 | fd10:10:0:10::1 | fw.lan |
| Switch de distribuição | 10 | 10.10.10.2 | fd10:10:0:10::2 | sw-dist.lan |
| Switch de acesso | 10 | 10.10.10.3 | fd10:10:0:10::3 | sw-acesso.lan |
| Access Point | 10 | 10.10.10.4 | fd10:10:0:10::4 | ap01.lan |
| Estação de TI (gerência) | 10 | 10.10.10.10 | fd10:10:0:10::10 | ti.lan |
| **Servidor VerbaClara** | 20 | **10.10.20.10** | fd10:10:0:20::10 | **verbaclara.lan** |
| Estações PT01 a PT10 | 30 | 10.10.30.11 a 10.10.30.20 (reserva DHCP) | SLAAC | pt01.lan ... pt10.lan |
| Estação da coordenação (PT13) | 30 | 10.10.30.21 (reserva DHCP) | SLAAC | coordenacao.lan |
| Impressora multifuncional | 30 | 10.10.30.30 | SLAAC | impressora.lan |
| Pool DHCP (notebooks/Wi-Fi interno) | 30 | 10.10.30.33 a 10.10.30.62 | SLAAC | – |
| Pool DHCP visitantes | 40 | 10.10.40.10 a 10.10.40.250 | SLAAC | – |

### Configuração das portas dos switches
| Switch | Portas | Modo | VLANs |
| :--- | :--- | :--- | :--- |
| Distribuição | 1 (uplink firewall) | Trunk | 10, 20, 30, 40 |
| Distribuição | 2 (servidor) | Acesso | 20 |
| Distribuição | 3 (estação TI) | Acesso | 10 |
| Distribuição | 8 (downlink acesso) | Trunk | 10, 30, 40 |
| Acesso | 1 a 10 (PT01 a PT10) | Acesso | 30 |
| Acesso | 11 (impressora) | Acesso | 30 |
| Acesso | 12 (access point, PoE) | Trunk | 10 (nativa), 30, 40 |
| Acesso | 13 (coordenação) | Acesso | 30 |
| Acesso | 14 a 23 | Desativadas (reserva) | – |
| Acesso | 24 (uplink distribuição) | Trunk | 10, 30, 40 |

### Redes Wi-Fi (SSIDs)
| SSID | VLAN | Segurança |
| :--- | :-: | :--- |
| LAB-PESQUISA | 30 | WPA3-Enterprise ou WPA2/WPA3-Personal com senha forte |
| LAB-VISITANTE | 40 | WPA2-Personal, isolamento de clientes ativado |

## 2.3 Matriz de fluxo de tráfego e regras de firewall (ACLs)

Política padrão: **negar tudo**. Somente os fluxos abaixo são explicitamente permitidos. As regras são aplicadas no firewall OPNsense, na ordem listada.

| # | Origem | Destino | Protocolo | Porta(s) | Ação | Justificativa |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- |
| 1 | VLAN 30 (Usuários) | 10.10.20.10 (Servidor) | TCP | 443 | Permitir | Acesso ao VerbaClara via HTTPS |
| 2 | VLAN 30 (Usuários) | 10.10.20.10 (Servidor) | TCP | 80 | Permitir | Redirecionamento automático para HTTPS |
| 3 | VLAN 30 (Usuários) | 10.10.30.1 (Firewall) | UDP/TCP | 53 | Permitir | DNS local (resolve `verbaclara.lan`) |
| 4 | VLAN 30 (Usuários) | 10.10.30.1 (Firewall) | UDP | 67/68 | Permitir | DHCP |
| 5 | VLAN 30 (Usuários) | Internet | TCP | 80, 443 | Permitir | Navegação web |
| 6 | VLAN 30 (Usuários) | VLAN 10 (Gerência) | Qualquer | Qualquer | **Negar** | Usuários não acessam os ativos de rede |
| 7 | VLAN 30 (Usuários) | VLAN 20 (Servidores) | Qualquer | Qualquer | **Negar** | Bloqueia tudo além das regras 1 e 2 (ex.: SSH, banco de dados) |
| 8 | 10.10.10.10 (Estação TI) | VLAN 10 (Ativos) | TCP | 22, 443 | Permitir | Gerência dos switches, AP e firewall |
| 9 | 10.10.10.10 (Estação TI) | 10.10.20.10 (Servidor) | TCP | 22, 443 | Permitir | Manutenção do servidor |
| 10 | 10.10.20.10 (Servidor) | Internet | TCP | 443 | Permitir | Atualizações do sistema e cotação de moedas |
| 11 | 10.10.20.10 (Servidor) | 10.10.20.1 (Firewall) | UDP | 53, 123 | Permitir | DNS e sincronização de horário (NTP) |
| 12 | VLAN 20 (Servidores) | VLAN 30 (Usuários) | Qualquer | Qualquer | **Negar** | Servidor não inicia conexões com estações |
| 13 | VLAN 40 (Visitantes) | Internet | TCP/UDP | 53, 80, 443 | Permitir | Somente internet |
| 14 | VLAN 40 (Visitantes) | 10.10.0.0/16 (Redes internas) | Qualquer | Qualquer | **Negar** | Visitantes isolados da rede interna |
| 15 | Internet | Firewall (WAN) | UDP | 51820 | Permitir | VPN WireGuard da coordenação |
| 16 | VLAN 99 (VPN) | 10.10.20.10 (Servidor) | TCP | 443 | Permitir | Coordenação acessa o sistema de casa |
| 17 | Internet | Qualquer rede interna | Qualquer | Qualquer | **Negar** | Nenhum serviço interno exposto à internet |
| 18 | Qualquer | Qualquer | Qualquer | Qualquer | **Negar** | Regra padrão (deny all) |

> Observação: o PostgreSQL (TCP 5432) **não** fica acessível pela rede. Ele roda em uma rede interna do Docker, visível somente para a aplicação.

## 2.4 Arquitetura do serviço de software livre

O VerbaClara é a versão comercializada do software livre **WYGIWYH** (gestão financeira, licença GNU AGPL-3.0), empacotado e configurado pela nossa equipe.

### Pilha de software
| Camada | Software livre | Versão sugerida | Função |
| :--- | :--- | :--- | :--- |
| Sistema operacional | Ubuntu Server LTS | 24.04 | Base do servidor |
| Contêineres | Docker Engine + Docker Compose | Estável atual | Executa os serviços de forma isolada e reproduzível |
| Proxy reverso | Nginx | Estável atual | Recebe as conexões HTTPS e encaminha para a aplicação |
| Certificado | Certificado interno (CA própria do laboratório) | – | Criptografia HTTPS na rede local |
| Aplicação | WYGIWYH (Python/Django) | Última estável | Sistema de gestão financeira |
| Tarefas em segundo plano | Procrastinate (dentro do contêiner da aplicação) | Junto com a aplicação | Transações recorrentes, parcelas e tarefas agendadas |
| Banco de dados | PostgreSQL | 15 | Armazena contas, transações e usuários |
| Firewall / roteador | OPNsense | Estável atual | VLANs, firewall, DHCP, DNS e VPN |
| VPN | WireGuard (no OPNsense) | – | Acesso remoto seguro |
| Monitoramento (opcional) | Uptime Kuma | Estável atual | Alerta se o sistema ficar fora do ar |
| Backup | `pg_dump` + `cron` | – | Cópia diária do banco para o HD externo |

### Diagrama do servidor
```
 Estação (navegador)
        |
        |  HTTPS 443  (https://verbaclara.lan)
        v
 +--------------------------------------------------------------+
 |  SERVIDOR VERBACLARA - Ubuntu Server 24.04 - 10.10.20.10     |
 |                                                              |
 |   [ Nginx ]  porta 443 (TLS)                                 |
 |       |                                                      |
 |       |  HTTP 8000 (somente local)                           |
 |       v                                                      |
 |   +------------------- Docker Compose -------------------+   |
 |   |  [ verbaclara_app ]  <---->  [ verbaclara_db ]       |   |
 |   |   Django / WYGIWYH            PostgreSQL 15          |   |
 |   |   + tarefas agendadas         (volume persistente)   |   |
 |   |   (Gunicorn + Procrastinate)                         |   |
 |   |                                                      |   |
 |   +------------------------------------------------------+   |
 |                                                              |
 |   cron 02:00  ->  pg_dump  ->  HD externo USB (/mnt/backup)  |
 +--------------------------------------------------------------+
```

### Ambientes
| Ambiente | Onde roda | Finalidade |
| :--- | :--- | :--- |
| Produção | Servidor local do laboratório (VLAN 20) | Uso real pelo cliente |
| Demonstração | AWS EC2 (Learner Lab da turma) | Test drive para o gestor antes da compra |

Os arquivos de implantação (`docker-compose.yml`, `.env.example` e configuração do Nginx) estão na pasta [`/iac`](../iac/), e são os mesmos para os dois ambientes.
