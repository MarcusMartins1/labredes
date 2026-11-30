#!/bin/bash
# Backup diário do banco do VerbaClara para o HD externo
# Agendar no cron (sudo crontab -e):
#   0 2 * * * /opt/verbaclara/iac/backup.sh
set -e
DESTINO=/mnt/backup/verbaclara
mkdir -p "$DESTINO"
DATA=$(date +%Y-%m-%d)
docker exec verbaclara_db pg_dump -U verbaclara verbaclara | gzip > "$DESTINO/verbaclara-$DATA.sql.gz"
# Mantém apenas os últimos 30 backups
ls -1t "$DESTINO"/verbaclara-*.sql.gz | tail -n +31 | xargs -r rm --
echo "Backup concluído: $DESTINO/verbaclara-$DATA.sql.gz"
