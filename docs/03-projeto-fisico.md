# 3. Projeto Físico (Physical Design Document)

> O projeto físico mapeia a implementação real: infraestrutura, cabeamento estruturado e equipamentos.

## 3.1 Premissas
- Sala do laboratório com aproximadamente **8 m x 6 m**, uma porta de entrada.
- **10 estações de trabalho** em bancadas junto às paredes, 1 mesa de coordenação, 1 impressora e 1 access point no teto.
- Rack de parede de 12U instalado próximo à porta, a 1,80 m do piso, em local ventilado.
- Cabeamento horizontal **Cat6 U/UTP**, seguindo a norma ABNT NBR 14565 / ANSI/TIA-568.
- Encaminhamento por **eletrocalha perfurada** junto ao teto e descida em **canaleta** até cada ponto, com caixas de passagem nas mudanças de direção.

## 3.2 Planta baixa e lançamento de cabos

Total de **14 pontos de rede**: PT01 a PT10 (estações), PT11 (impressora), PT12 (access point), PT13 (coordenação) e PT14 (reserva).

```
                              8,00 m
   +---------------------------------------------------------------+
   | [RACK]========== ELETROCALHA (teto, perímetro) ==============+ |
   |  12U  ||                                                     || |
   |  PORTA||  PT01      PT02      PT03      PT04      PT05       || |
   |  ___  ||  [PC]      [PC]      [PC]      [PC]      [PC]       || |
   | |   | ||  ====== BANCADA NORTE (canaleta sob a bancada) ===  || |
   | |   | ||                                                     || |
   |  ---  ||                                                     || |
   |       ||                        (AP)                         || | 6,00 m
   |  PT11 ||                        PT12                         || |
   | [IMPR]||                    (teto, centro)                   || |
   |       ||                                                     || |
   |  PT14 ||  ====== BANCADA SUL (canaleta sob a bancada) =====  || |
   | (resv)||  [PC]      [PC]      [PC]      [PC]      [PC]       || |
   |       ||  PT06      PT07      PT08      PT09      PT10       || |
   |       ||                                         +---------+ || |
   |       ||                                         |COORDEN. | || |
   |       ++=========================================+ PT13    +=+| |
   |                                                  +---------+   |
   +---------------------------------------------------------------+

   LEGENDA
   ===  Eletrocalha perfurada 100x50 mm junto ao teto (perímetro)
   ||   Descida vertical em canaleta 50x20 mm
   PTxx Ponto de rede (tomada RJ45 Cat6 fêmea em caixa de sobrepor)
   (AP) Access Point fixado no teto, alimentado por PoE
```

### Estimativa de comprimento dos cabos
| Pontos | Trajeto | Comprimento médio | Quantidade | Total |
| :--- | :--- | :-: | :-: | :-: |
| PT01 a PT05 | Rack → eletrocalha parede norte → descida | 9 m | 5 | 45 m |
| PT06 a PT10 | Rack → eletrocalha parede oeste/sul → descida | 16 m | 5 | 80 m |
| PT11, PT14 | Rack → descida direta | 4 m | 2 | 8 m |
| PT12 (AP) | Rack → eletrocalha → centro do teto | 8 m | 1 | 8 m |
| PT13 | Rack → eletrocalha parede sul/leste | 18 m | 1 | 18 m |
| **Subtotal** | | | **14** | **159 m** |
| Folga técnica (sobra no rack e nas caixas, ~30%) | | | | 48 m |
| **Total** | | | | **≈ 207 m → 1 caixa de 305 m** |

Todos os enlaces ficam bem abaixo do limite de 90 m do enlace permanente.

## 3.3 Layout e ocupação do rack (elevação, 12U)

Rack de parede 19" com 12U e 570 mm de profundidade.

```
======================================================================
                    TETO DO RACK (VENTILAÇÃO SUPERIOR)
======================================================================
[U12] [=================== CALHA DE TOMADAS (PDU) 8T ======================]
[U11] [=== BANDEJA FIXA: ROTEADOR/FIREWALL OPNsense + MODEM DA OPERADORA ==]
[U10] [------------------ GUIA DE CABO HORIZONTAL 1U ---------------------]
[U09] [=============== SWITCH DE DISTRIBUIÇÃO (GERENCIÁVEL 8P) ============]
[U08] [------------------ GUIA DE CABO HORIZONTAL 1U ---------------------]
[U07] [=================== PATCH PANEL 01 CAT6 24P (PT01-PT14) ===========]
[U06] [------------------ GUIA DE CABO HORIZONTAL 1U ---------------------]
[U05] [=================== SWITCH DE ACESSO 24P GIGABIT PoE ===============]
[U04] [=== BANDEJA FIXA: SERVIDOR VERBACLARA (MINI PC) + HD BACKUP USB ====]
[U03] [======================== ESPAÇO VAGO / RESERVA =====================]
[U02] [     NO-BREAK SENOIDAL RACK MOUNT 1500VA                            ] (2U)
[U01] [____________________________________________________________________]
======================================================================
                          BASE DO RACK
======================================================================
                    ::: ORGANIZADORES LATERAIS :::
  (Passam verticalmente da base ao topo nas laterais esquerda e direita)
```

| Posição | Equipamento | Altura | Observação |
| :-: | :--- | :-: | :--- |
| U12 | Calha de tomadas 8 tomadas | 1U | Alimentada pelo nobreak |
| U11 | Bandeja com firewall + modem | 1U | Firewall é um mini appliance de 4 portas |
| U10 | Guia de cabos | 1U | Organiza os cabos do firewall |
| U09 | Switch de distribuição | 1U | 8 portas Gigabit gerenciável |
| U08 | Guia de cabos | 1U | |
| U07 | Patch panel Cat6 24 portas | 1U | 14 portas usadas, 10 reservas |
| U06 | Guia de cabos | 1U | Patch cords do patch panel para o switch |
| U05 | Switch de acesso PoE | 1U | 24 portas Gigabit, PoE para o AP |
| U04 | Bandeja com servidor e HD de backup | 1U | Mini PC deitado na bandeja |
| U03 | Reserva | 1U | Expansão futura |
| U01–U02 | Nobreak | 2U | Na base, por ser o equipamento mais pesado |

**Ocupação:** 11U de 12U (92%), com 1U de reserva.

## 3.4 Plano de identificação de cabos

Padrão de etiquetagem baseado na ANSI/TIA-606: `[RACK]-[PATCH PANEL]-[PORTA]`, com a mesma etiqueta nas duas pontas do cabo, no patch panel e na tomada.

- **Cabos horizontais:** etiqueta autolaminada nas duas pontas, a 10 cm do conector.
- **Patch cords (cores):** azul = estações, amarelo = impressora/AP, vermelho = servidor, verde = uplinks entre equipamentos, cinza = gerência.

| Etiqueta | Ponto | Patch Panel / Porta | Switch / Porta | VLAN | Equipamento | Cor do patch cord |
| :--- | :-: | :-: | :-: | :-: | :--- | :-: |
| R01-PP01-01 | PT01 | PP01 / 01 | SW-ACESSO / 01 | 30 | Estação 01 | Azul |
| R01-PP01-02 | PT02 | PP01 / 02 | SW-ACESSO / 02 | 30 | Estação 02 | Azul |
| R01-PP01-03 | PT03 | PP01 / 03 | SW-ACESSO / 03 | 30 | Estação 03 | Azul |
| R01-PP01-04 | PT04 | PP01 / 04 | SW-ACESSO / 04 | 30 | Estação 04 | Azul |
| R01-PP01-05 | PT05 | PP01 / 05 | SW-ACESSO / 05 | 30 | Estação 05 | Azul |
| R01-PP01-06 | PT06 | PP01 / 06 | SW-ACESSO / 06 | 30 | Estação 06 | Azul |
| R01-PP01-07 | PT07 | PP01 / 07 | SW-ACESSO / 07 | 30 | Estação 07 | Azul |
| R01-PP01-08 | PT08 | PP01 / 08 | SW-ACESSO / 08 | 30 | Estação 08 | Azul |
| R01-PP01-09 | PT09 | PP01 / 09 | SW-ACESSO / 09 | 30 | Estação 09 | Azul |
| R01-PP01-10 | PT10 | PP01 / 10 | SW-ACESSO / 10 | 30 | Estação 10 | Azul |
| R01-PP01-11 | PT11 | PP01 / 11 | SW-ACESSO / 11 | 30 | Impressora | Amarelo |
| R01-PP01-12 | PT12 | PP01 / 12 | SW-ACESSO / 12 | Trunk | Access Point | Amarelo |
| R01-PP01-13 | PT13 | PP01 / 13 | SW-ACESSO / 13 | 30 | Coordenação | Azul |
| R01-PP01-14 | PT14 | PP01 / 14 | Desconectado | – | Reserva | – |
| R01-UPL-01 | – | – | FW / LAN ↔ SW-DIST / 01 | Trunk | Uplink firewall | Verde |
| R01-UPL-02 | – | – | SW-DIST / 08 ↔ SW-ACESSO / 24 | Trunk | Uplink acesso | Verde |
| R01-SRV-01 | – | – | SW-DIST / 02 | 20 | Servidor VerbaClara | Vermelho |
| R01-GER-01 | – | – | SW-DIST / 03 | 10 | Estação de TI | Cinza |

## 3.5 Plano de certificação dos cabos

Após a instalação, cada enlace permanente (do patch panel até a tomada) deve ser testado com um **certificador de cabos Cat6** (ex.: Fluke DSX ou equivalente), e o relatório deve ser anexado a esta documentação.

### Parâmetros testados
| Parâmetro | O que mede | Critério |
| :--- | :--- | :--- |
| Mapa de fios (Wire Map) | Pares invertidos, cruzados ou abertos | Todos os 8 fios corretos (T568A ou T568B, mesmo padrão em todo o projeto) |
| Comprimento | Tamanho do enlace | ≤ 90 m (enlace permanente) |
| Perda de inserção (atenuação) | Perda de sinal ao longo do cabo | Abaixo do limite Cat6 em toda a faixa de 1 a 250 MHz |
| NEXT (paradiafonia) | Interferência entre pares na mesma ponta | Acima do limite Cat6 (maior margem é melhor) |
| PS NEXT | Soma da interferência de todos os pares | Acima do limite Cat6 |
| FEXT / ACR-F | Interferência medida na ponta oposta | Acima do limite Cat6 |
| Perda de retorno | Reflexão do sinal por emendas e conectores | Acima do limite Cat6 |
| Atraso de propagação / Delay skew | Diferença de tempo entre os pares | ≤ 498 ns / ≤ 44 ns (enlace permanente) |

O resultado só é **APROVADO** quando todos os parâmetros têm margem positiva em relação aos limites da norma ANSI/TIA-568.2-D para Cat6. Os limites exatos de cada parâmetro por frequência são aplicados automaticamente pelo certificador ao selecionar o perfil "TIA Cat 6 Perm. Link".

### Relatório de testes (a preencher na certificação)
| Etiqueta | Comprimento (m) | Wire Map | Perda de inserção (margem dB) | NEXT (margem dB) | FEXT / ACR-F (margem dB) | Perda de retorno (margem dB) | Resultado |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R01-PP01-01 | | | | | | | |
| R01-PP01-02 | | | | | | | |
| R01-PP01-03 | | | | | | | |
| R01-PP01-04 | | | | | | | |
| R01-PP01-05 | | | | | | | |
| R01-PP01-06 | | | | | | | |
| R01-PP01-07 | | | | | | | |
| R01-PP01-08 | | | | | | | |
| R01-PP01-09 | | | | | | | |
| R01-PP01-10 | | | | | | | |
| R01-PP01-11 | | | | | | | |
| R01-PP01-12 | | | | | | | |
| R01-PP01-13 | | | | | | | |
| R01-PP01-14 | | | | | | | |
