# /iac – Implantação automatizada do VerbaClara

Arquivos para subir o serviço de forma idêntica em qualquer servidor Linux com Docker.

| Arquivo | Função |
| :--- | :--- |
| `docker-compose.yml` | Define os 2 contêineres: aplicação (servidor web + tarefas agendadas) e banco PostgreSQL |
| `.env.example` | Modelo de configuração (copiar para `.env` e preencher) |
| `nginx/verbaclara.conf` | Proxy reverso com HTTPS para o ambiente do laboratório |
| `nginx/verbaclara-demo.conf` | Proxy reverso da demonstração na AWS, com a marca VerbaClara |
| `nginx/favicon.svg` | Ícone VerbaClara usado pelo Nginx da demonstração |
| `seed-demo.py` | Dados fictícios da demonstração |
| `backup.sh` | Backup diário do banco de dados para o HD externo |

---

## A. Ambiente de demonstração na AWS (infraestrutura da turma)

Ambiente em uso: **http://98.89.22.40** (o IP público muda quando o Learner Lab reinicia).

```
Navegador ──HTTP 80──> Nginx (marca VerbaClara) ──127.0.0.1:8000──> verbaclara_app ──> verbaclara_db
```

### 1. Criar a instância (nível gratuito)
EC2 → **Executar instâncias**:

| Campo | Valor |
| :--- | :--- |
| Nome | `verbaclara-demo` |
| AMI | Ubuntu Server 24.04 LTS (qualificada para o nível gratuito) |
| Tipo | t2.micro |
| Par de chaves | vockey |
| Rede | Permitir SSH e **Permitir HTTP da Internet** |
| Armazenamento | 20 GiB gp3 (limite gratuito: 30 GB somando todas as instâncias) |

Conectar: selecionar a instância → **Conectar** → **EC2 Instance Connect** (usuário `ubuntu`).

### 2. Memória extra (swap de 2 GB, necessário na t2.micro)
```bash
sudo dd if=/dev/zero of=/swapfile bs=1M count=2048
sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
free -h
```

### 3. Docker
```bash
curl -fsSL https://get.docker.com | sudo sh
sudo docker compose version
```

### 4. Baixar este repositório e configurar o `.env`
```bash
git clone https://github.com/MarcusMartins1/labredes.git ~/labredes
cd ~/labredes/iac
cp .env.example .env
IP=$(curl -s https://checkip.amazonaws.com)
sed -i \
 -e "s|^URL=.*|URL=http://$IP|" \
 -e "s|^DJANGO_ALLOWED_HOSTS=.*|DJANGO_ALLOWED_HOSTS=$IP localhost 127.0.0.1|" \
 -e "s|^SECRET_KEY=.*|SECRET_KEY=$(openssl rand -hex 32)|" \
 -e "s|^SQL_PASSWORD=.*|SQL_PASSWORD=$(openssl rand -hex 16)|" \
 -e "s|^ADMIN_PASSWORD=.*|ADMIN_PASSWORD=S1mples|" \
 .env
```

### 5. Subir a aplicação
```bash
sudo docker compose up -d
sudo docker compose logs -f web     # aguardar "Listening at: http://0.0.0.0:8000" e sair com Ctrl+C
curl -sI http://127.0.0.1:8000/login/ | head -1   # deve responder 200 OK
```

### 6. Nginx (porta 80 + marca VerbaClara)
```bash
sudo apt update && sudo apt install -y nginx
sudo cp nginx/verbaclara-demo.conf /etc/nginx/sites-available/verbaclara
sudo mkdir -p /var/www/verbaclara && sudo cp nginx/favicon.svg /var/www/verbaclara/
sudo rm -f /etc/nginx/sites-enabled/default
sudo ln -sf /etc/nginx/sites-available/verbaclara /etc/nginx/sites-enabled/verbaclara
sudo nginx -t && sudo systemctl reload nginx
```
O Nginx oculta o logotipo, o nome e o ícone do software original, como pede o modelo do manual.

### 7. Dados fictícios da demonstração
```bash
sudo docker compose exec -T web python manage.py shell < seed-demo.py
```
Carrega a moeda Real, as 5 rubricas e a verba FAPITEC com histórico de julho a novembro. A verba do CNPq, o parcelamento e a recorrência são cadastrados pela interface, seguindo os vídeos 2 a 4 ([roteiro](../docs/06-roteiro-videos.md)).

### 8. Teste rápido de funcionamento
Acessar `http://IP-PUBLICO` numa janela anônima e entrar com `demo@verbaclara.com` / `S1mples`:
1. A visão **Mensal** de novembro mostra os lançamentos e o resumo.
2. **+ → Despesa** registra um gasto em um projeto e rubrica.
3. **Insights → Ano → Visão Geral** mostra o total por rubrica.

### 9. Quando o Learner Lab reiniciar (IP novo)
```bash
cd ~/labredes/iac
IP=$(curl -s https://checkip.amazonaws.com)
sed -i -e "s|^URL=.*|URL=http://$IP|" -e "s|^DJANGO_ALLOWED_HOSTS=.*|DJANGO_ALLOWED_HOSTS=$IP localhost 127.0.0.1|" .env
sudo docker compose up -d
```
Depois, atualizar o link da demonstração no README, no manual e na landing page.

---

## B. Ambiente de produção no laboratório (servidor local)

Servidor: Ubuntu Server 24.04, IP `10.10.20.10`, VLAN 20 (ver [Projeto Lógico](../docs/02-projeto-logico.md)).

1. Instalar Docker e Git (comandos da seção A.3, versão Ubuntu).
2. Clonar o repositório em `/opt/verbaclara` e criar o `.env` com:
   ```
   URL=https://verbaclara.lan
   HTTPS_ENABLED=true
   DJANGO_ALLOWED_HOSTS=verbaclara.lan 10.10.20.10 localhost
   OUTBOUND_PORT=8000
   ```
3. Subir os contêineres: `sudo docker compose up -d`.
4. Instalar o Nginx (`sudo apt install -y nginx`), gerar o certificado interno em `/etc/ssl/verbaclara/` e ativar o arquivo `nginx/verbaclara.conf`.
5. No firewall OPNsense, criar o registro DNS `verbaclara.lan → 10.10.20.10`.
6. Agendar o backup diário: `sudo crontab -e` e adicionar `0 2 * * * /opt/verbaclara/iac/backup.sh`.
7. Liberar no firewall do Ubuntu apenas as portas necessárias:
   ```bash
   sudo ufw allow from 10.10.30.0/26 to any port 80,443 proto tcp
   sudo ufw allow from 10.10.99.0/28 to any port 443 proto tcp
   sudo ufw allow from 10.10.10.10 to any port 22 proto tcp
   sudo ufw enable
   ```

> **Atenção:** o Docker publica portas por fora do UFW. Por isso o `docker-compose.yml` publica a aplicação apenas em `127.0.0.1`: só o Nginx, no próprio servidor, consegue acessá-la.

---

## Comandos úteis
| Ação | Comando |
| :--- | :--- |
| Ver status | `sudo docker compose ps` |
| Ver logs | `sudo docker compose logs -f` |
| Parar | `sudo docker compose down` |
| Atualizar para a versão mais recente | `sudo docker compose pull && sudo docker compose up -d` |
| Backup manual | `sudo ./backup.sh` |
