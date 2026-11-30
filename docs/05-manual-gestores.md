# 📘 Manual Executivo: VerbaClara – Gestão de Recursos de Pesquisa

> **Empresa Fornecedora:** Marcus Martins  
> **Categoria do Serviço:** Gestão Financeira e Prestação de Contas  
> **Modelo de Implantação:** Instalação Local (na infraestrutura do cliente) realizada pela nossa equipe

---

## 1. O que é e para que serve?

O **VerbaClara** é uma solução instalada diretamente na rede da sua instituição para ajudar coordenadores de laboratórios e grupos de pesquisa a **saber exatamente quanto, onde e quando cada valor recebido foi investido**, facilitando a prestação de contas aos órgãos financiadores com total privacidade e controle local.

**Principais benefícios para a instituição:**
* **Prestação de contas sem dor de cabeça:** Cada gasto fica registrado com data, categoria e projeto, permitindo montar a devolutiva aos financiadores em minutos, e não em dias.
* **Visão clara do orçamento:** Mostra em tempo real quanto já foi gasto e quanto ainda resta de cada verba, evitando estourar o orçamento ou deixar recursos parados.
* **Privacidade dos dados financeiros:** Todas as informações ficam guardadas em um equipamento dentro da própria instituição, sem depender de serviços externos.
* **Controle de compras parceladas e recorrentes:** Acompanha automaticamente parcelas de equipamentos e despesas que se repetem todo mês, como assinaturas e serviços.

---

## 2. Como funciona a contratação e implantação local

Diferente de sistemas que dependem de mensalidades em nuvem, o **VerbaClara** é implantado **dentro da sua instituição**, garantindo velocidade máxima na rede interna:

1. **Aquisição dos Equipamentos:** Sua instituição providencia o computador/servidor local e os itens básicos listados na tabela abaixo.
2. **Instalação Chave na Mão:** A equipe técnica da **Marcus Martins** realiza toda a instalação do sistema, configuração de segurança, cadastro inicial das contas e projetos de pesquisa e treinamento dos usuários.
3. **Acesso Interno Simplificado:** Após a instalação, coordenadores e equipe administrativa acessam o sistema pelo navegador de qualquer computador conectado à rede do laboratório (ou via acesso remoto seguro).

---

## 3. Lista de Compras: Equipamentos Necessários (Infraestrutura Local)

Para que nossa equipe instale o sistema e ele opere sem lentidão, sua instituição precisará disponibilizar a seguinte estrutura física local:

| Equipamento | Especificação Mínima (Para Cotação) | Obrigatório? | Para que serve na solução? |
| :--- | :--- | :---: | :--- |
| **Servidor Local / Mini PC Dedicado** | Processador Intel Core i5 ou equivalente, 16 GB de RAM, SSD de 512 GB, 1 porta de rede Gigabit | Sim | **Equipamento principal** onde o sistema é instalado e onde os registros financeiros ficam armazenados. |
| **Roteador / Firewall** | Mini appliance com 4 portas de rede Gigabit | Sim | Conecta o laboratório à internet, separa a rede em áreas seguras e permite o acesso remoto da coordenação. |
| **Switch de Rede** | Switch gerenciável Gigabit de 24 portas, com alimentação PoE | Sim | Interliga as estações de trabalho, a impressora e a antena Wi-Fi. |
| **Switch de Distribuição** | Switch gerenciável Gigabit de 8 portas | Recomendado | Liga o servidor e o switch das estações ao firewall, mantendo o servidor separado dos usuários. |
| **Access Point Wi-Fi** | Antena Wi-Fi 6 dual band, alimentada pelo cabo de rede | Recomendado | Permite acessar o sistema por notebooks e oferece uma rede separada para visitantes. |
| **Rack de Parede** | Rack 12U com porta e ventilação | Sim | Organiza e protege servidor, switches, firewall e nobreak. |
| **Cabeamento Estruturado** | Cabos Cat6, patch panel, tomadas de rede e canaletas | Sim | Leva a rede até cada mesa de trabalho. |
| **Nobreak** | Nobreak senoidal de 1500VA | Sim | Protege o servidor contra quedas de energia e evita perda de dados financeiros. |
| **HD Externo para Backup** | HD externo de 2 TB | Sim | Guarda cópias diárias dos dados financeiros. |
| **Computadores de Trabalho** | Desktop com 8 GB de RAM e navegador atualizado | Sim | Estações onde a equipe registra gastos e consulta relatórios. Não é preciso instalar nenhum programa. |
| **Impressora Multifuncional** | Impressora com scanner, conectada à rede | Recomendado | Digitalização de notas fiscais e comprovantes e impressão de relatórios. |

> **Resumo para o Setor de Compras:** Caso o laboratório já possua rede cabeada, roteador e computadores funcionando, o único investimento em hardware será a compra de 1 mini PC dedicado, 1 nobreak e 1 HD externo para backup (cerca de R$ 7 mil). O orçamento completo está no [BOM](04-bom-orcamento.md).

---

## 4. Acesso à Versão de Demonstração na Nuvem (Test Drive)

Antes de adquirir os equipamentos ou agendar a instalação local, você pode testar todas as funcionalidades do sistema através do nosso ambiente de demonstração hospedado na nuvem:

* **Link de Acesso (Nuvem):** `http://98.89.22.40`
* **Usuário:** `demo@verbaclara.com`
* **Senha:** `S1mples`

### Roteiro de Avaliação Rápida (3 minutos):
1. **Painel Principal:** Ao entrar, observe o resumo do mês com o total de entradas (verbas recebidas), saídas (gastos) e o saldo disponível de cada conta.
2. **Simulação Prática:** Clique no botão amarelo **+** no canto inferior direito, escolha **Despesa** e registre uma compra fictícia (por exemplo, "Reagentes – R$ 450,00") escolhendo o projeto e a rubrica.
3. **Relatórios Gerenciais:** No menu lateral, abra **Insights**, escolha **Ano** e clique em **Visão Geral** para ver o total gasto em cada rubrica. Em **Barras**, os mesmos números aparecem em gráfico, prontos para a prestação de contas.

*(Nota: Este ambiente na nuvem utiliza dados fictícios apenas para demonstração e é reiniciado periodicamente pela nossa equipe.)*

---

## 5. Manual de Primeiros Passos (após a instalação local)

1. **Abrir o sistema:** Em qualquer computador do laboratório, abra o navegador (Chrome, Firefox ou Edge) e digite **`https://verbaclara.lan`**. Dica: salve o endereço nos favoritos.
2. **Entrar:** Use o e-mail e a senha individuais entregues pela nossa equipe no dia da instalação. No primeiro acesso, troque a senha no menu do seu perfil.
3. **Conhecer as contas:** Cada verba de pesquisa (ex.: "Projeto CNPq 2026", "Edital FAPITEC") já estará cadastrada como uma conta, com o valor recebido como saldo inicial.
4. **Registrar um gasto:** Clique no botão amarelo **+** no canto inferior direito e escolha **Despesa**. Selecione a conta do projeto, informe valor, data, descrição e a categoria (rubrica): material de consumo, equipamentos, diárias ou serviços de terceiros.
5. **Consultar o saldo:** Na visão **Mensal**, o resumo à direita mostra quanto entrou (Renda), quanto saiu (Despesas) e o total. A aba **Contas** separa esses valores por verba.
6. **Preparar a prestação de contas:** Em **Insights → Ano → Visão Geral**, veja o total por rubrica. Na visão **Anual → Conta**, veja o resultado de cada projeto.

**Acesso de fora do laboratório (coordenação):** conecte-se primeiro à VPN do laboratório (configurada pela nossa equipe no seu notebook) e depois acesse o mesmo endereço.

---

## 6. Vídeos de Treinamento Rápido

| # | Vídeo | Duração | Link |
| :-: | :--- | :-: | :--- |
| 1 | Primeiro acesso e visão geral do painel | 1 min | [Assistir](https://drive.google.com/file/d/1yD4v5MJFJuokDBoW9rqYhaEPM-MQtt3i/view?usp=sharing) |
| 2 | Cadastrando uma verba de pesquisa (conta e saldo inicial) | 1 min | [Assistir](https://drive.google.com/file/d/1TAg99eoacXtVCJ1Q9hXFiaSapAa2ZziT/view?usp=sharing) |
| 3 | Registrando gastos por rubrica | 1 min | [Assistir](https://drive.google.com/file/d/1LD1J2zpA7GWCq7YEKF4wSIn-WQhmC6HD/view?usp=sharing) |
| 4 | Compras parceladas e despesas recorrentes | 1,5 min | [Assistir](https://drive.google.com/file/d/1Fbi43DCtEFDjASddIMN6vrWaL0e7fi2T/view?usp=sharing) |
| 5 | Gerando a visão para prestação de contas | 1 min | [Assistir](https://drive.google.com/file/d/1WO4YBD0rh04eCTiE4l8jIYuQLH4vDwXn/view?usp=sharing) |

---

## 7. Suporte e Implantação

* **Empresa Responsável:** Marcus Martins
* **Consultor Técnico:** Marcus Martins
* **Prazo de Instalação Local:** 3 a 5 dias úteis após a entrega dos equipamentos (incluindo cabeamento, certificação dos pontos e treinamento)
