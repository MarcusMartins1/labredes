# 4. BOM (Bill of Materials) com Orçamento Estimado

> Valores de referência estimados para o mercado brasileiro em 2026. **Devem ser confirmados com pelo menos 3 cotações** antes da compra.

Dimensionamento: 10 estações na área de trabalho + 1 estação da coordenação, 14 pontos de rede, crescimento previsto para até 20 estações.

## 4.1 Infraestrutura de rede e servidor (obrigatório)

| Item | Descrição Técnica | Qtd | Valor Unitário Estimado (R$) | Valor Total Estimado (R$) |
| :---: | :--- | :---: | :---: | :---: |
| 01 | Servidor VerbaClara – Mini PC (Intel Core i5 ou equivalente, 16 GB RAM, SSD NVMe 512 GB, 1 porta Gigabit), compatível com Ubuntu Server | 1 | R$ 3.500,00 | R$ 3.500,00 |
| 02 | Roteador/Firewall – Mini appliance com 4 portas Gigabit Intel, 8 GB RAM, SSD 128 GB, para OPNsense | 1 | R$ 1.800,00 | R$ 1.800,00 |
| 03 | Switch de distribuição gerenciável L2+ 8 portas Gigabit (VLAN 802.1Q, rack 19") | 1 | R$ 1.500,00 | R$ 1.500,00 |
| 04 | Switch de acesso gerenciável 24 portas Gigabit PoE+ (VLAN 802.1Q, rack 19") | 1 | R$ 2.800,00 | R$ 2.800,00 |
| 05 | Access Point Wi-Fi dual band (Wi-Fi 6), alimentação PoE, suporte a múltiplos SSIDs/VLANs | 1 | R$ 700,00 | R$ 700,00 |
| 06 | Rack de parede 19" 12U, 570 mm de profundidade, com porta de vidro e ventilação | 1 | R$ 900,00 | R$ 900,00 |
| 07 | Patch panel Cat6 24 portas (rack 19") | 1 | R$ 400,00 | R$ 400,00 |
| 08 | Guia de cabos horizontal 1U | 3 | R$ 60,00 | R$ 180,00 |
| 09 | Bandeja fixa 1U para rack 19" | 2 | R$ 120,00 | R$ 240,00 |
| 10 | Calha de tomadas 8 tomadas para rack 19" | 1 | R$ 150,00 | R$ 150,00 |
| 11 | Nobreak senoidal rack 2U 1500VA (autonomia mínima de 15 min para a carga do rack) | 1 | R$ 3.200,00 | R$ 3.200,00 |
| 12 | Caixa de cabo de rede Cat6 U/UTP (305 m) | 1 | R$ 900,00 | R$ 900,00 |
| 13 | Tomada RJ45 Cat6 fêmea (keystone) com caixa de sobrepor e espelho | 14 | R$ 25,00 | R$ 350,00 |
| 14 | Patch cord Cat6 1,5 m (cores conforme plano de identificação) | 30 | R$ 20,00 | R$ 600,00 |
| 15 | Infraestrutura: eletrocalha perfurada, canaletas, eletrodutos, caixas de passagem, parafusos e abraçadeiras | 1 | R$ 1.500,00 | R$ 1.500,00 |
| 16 | HD externo USB 2 TB para backup do banco de dados | 1 | R$ 450,00 | R$ 450,00 |
| 17 | Etiquetas autolaminadas para identificação de cabos (rolo) | 1 | R$ 80,00 | R$ 80,00 |
| | **Subtotal – Infraestrutura e servidor** | | | **R$ 19.250,00** |

## 4.2 Área de trabalho (caso o laboratório ainda não possua)

| Item | Descrição Técnica | Qtd | Valor Unitário Estimado (R$) | Valor Total Estimado (R$) |
| :---: | :--- | :---: | :---: | :---: |
| 18 | Computador desktop (Intel Core i5 ou equivalente, 8 GB RAM, SSD 256 GB) com monitor 23", teclado e mouse | 11 | R$ 3.800,00 | R$ 41.800,00 |
| 19 | Impressora multifuncional laser com scanner e conexão de rede | 1 | R$ 1.800,00 | R$ 1.800,00 |
| | **Subtotal – Área de trabalho** | | | **R$ 43.600,00** |

## 4.3 Serviços

| Item | Descrição | Qtd | Valor |
| :---: | :--- | :---: | :---: |
| 20 | Mão de obra de instalação, lançamento de cabos, montagem do rack, configuração (firewall, VLANs, servidor, VerbaClara) e certificação dos 14 pontos | Lote | Sob consulta |
| 21 | Treinamento dos usuários (1 sessão de 1 hora + vídeos de apoio) | Lote | Incluso na implantação |
| 22 | Licenças de software (Ubuntu Server, Docker, Nginx, PostgreSQL, OPNsense, WYGIWYH) | – | **R$ 0,00 (software livre)** |

## 4.4 Resumo do investimento

| Cenário | O que comprar | Valor estimado |
| :--- | :--- | :---: |
| **Completo** | Infraestrutura + servidor + área de trabalho | **R$ 62.850,00** |
| **Laboratório já possui computadores** | Infraestrutura + servidor | **R$ 19.250,00** |
| **Laboratório já possui rede funcionando** | Servidor + nobreak + HD de backup (itens 01, 11 e 16) | **R$ 7.150,00** |

> **Por que não um servidor de rack de R$ 25 mil?** O VerbaClara é um sistema leve: atende 10 a 20 usuários simultâneos com folga em um mini PC de 16 GB de RAM. Um servidor de rack com dois processadores Xeon seria superdimensionado para a carga do laboratório, aumentando custo, ruído e consumo de energia sem ganho real.
