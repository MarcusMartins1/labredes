# /iac – Implantação automatizada do VerbaClara

Arquivos para subir o serviço de forma idêntica em qualquer servidor Linux com Docker.

| Arquivo | Função |
| :--- | :--- |
| `docker-compose.yml` | Define os 2 contêineres: aplicação (servidor web + tarefas agendadas) e banco PostgreSQL |
| `.env.example` | Modelo de configuração (copiar para `.env` e preencher) |
| `nginx/verbaclara.conf` | Proxy reverso com HTTPS para o ambiente do laboratório |
| `backup.sh` | Backup diário do banco de dados para o HD externo |

---

## A. Ambiente de demonstração na AWS (infraestrutura da turma)

### Pré-requisitos
- Instância EC2 em execução (t2.micro ou maior) no AWS Academy Learner Lab.
- Grupo de segurança com a regra de entrada **HTTP (TCP 80)** liberada para `0.0.0.0/0`.

### 1. Conectar na instância
No console da AWS: selecione a instância → **Conectar** → **EC2 Instance Connect** → **Conectar**.

### 2. Criar memória extra (necessário na t2.micro, que tem só 1 GB de RAM)
```bash
sudo dd if=/dev/zero of=/swapfile bs=1M count=2048
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### 3. Instalar o Docker
Amazon Linux 2023 (usuário `ec2-user`):
```bash
sudo dnf install -y docker git
sudo systemctl enable --now docker
sudo mkdir -p /usr/local/lib/docker/cli-plugins
sudo curl -SL https://github.com/docker/compose/releases/latest/download/docker-compose-linux-x86_64 \
  -o /usr/local/lib/docker/cli-plugins/docker-compose
sudo chmod +x /usr/local/lib/docker/cli-plugins/docker-compose
```
Ubuntu (usuário `ubuntu`):
```bash
curl -fsSL https://get.docker.com | sudo sh
sudo apt install -y git
```

### 4. Baixar este repositório e configurar
```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git verbaclara
cd verbaclara/iac
cp .env.example .env
openssl rand -hex 32        # copie o código gerado para SECRET_KEY
nano .env                   # troque IP-PUBLICO-DA-INSTANCIA, senhas e SECRET_KEY
```

### 5. Subir o serviço
```bash
sudo docker compose up -d
sudo docker compose ps          # os 2 contêineres devem aparecer como "running"
sudo docker compose logs -f web # Ctrl+C para sair dos logs
```
Acesse `http://IP-PUBLICO-DA-INSTANCIA` e entre com o `ADMIN_EMAIL` e o `ADMIN_PASSWORD` definidos no `.env`.

### 6. Quando o Learner Lab reiniciar
O IP público muda a cada nova sessão (a menos que se use um IP elástico). Atualize `URL` e `DJANGO_ALLOWED_HOSTS` no `.env` e rode:
```bash
cd ~/verbaclara/iac && sudo docker compose up -d
```

### Teste rápido de funcionamento
1. Abrir o endereço da instância no navegador e fazer login.
2. Criar uma conta (ex.: "Projeto CNPq 2026") com saldo inicial.
3. Lançar uma despesa (ex.: "Reagentes – R$ 450,00", categoria "Material de consumo").
4. Conferir o lançamento na visão mensal e o gráfico por categoria.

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

> **Atenção:** o Docker publica portas por fora do UFW. Por isso, no laboratório a aplicação deve ser publicada apenas em `127.0.0.1` — troque a linha de portas do serviço `web` no `docker-compose.yml` para `"127.0.0.1:${OUTBOUND_PORT:-8000}:${INTERNAL_PORT:-8000}"`. Assim, só o Nginx consegue acessar a aplicação.

---

## Comandos úteis
| Ação | Comando |
| :--- | :--- |
| Ver status | `sudo docker compose ps` |
| Ver logs | `sudo docker compose logs -f` |
| Parar | `sudo docker compose down` |
| Atualizar para a versão mais recente | `sudo docker compose pull && sudo docker compose up -d` |
| Backup manual | `sudo ./backup.sh` |
