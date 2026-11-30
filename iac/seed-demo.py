# Dados fictícios da demonstração (verba FAPITEC com histórico de julho a novembro/2026)
# Uso: sudo docker compose exec -T web python manage.py shell < seed-demo.py
# Pode ser executado mais de uma vez: não duplica os lançamentos.
from decimal import Decimal as D
from datetime import date
from django.contrib.auth import get_user_model
from apps.users.models import UserSettings
from apps.currencies.models import Currency
from apps.accounts.models import Account
from apps.transactions.models import Transaction, TransactionCategory
u = get_user_model().objects.get(email="demo@verbaclara.com")
s, _ = UserSettings.objects.get_or_create(user=u); s.language = "pt-br"; s.timezone = "America/Sao_Paulo"; s.save()
brl, _ = Currency.objects.get_or_create(code="BRL", defaults=dict(name="Real", prefix="R$ ", decimal_places=2))
cats = {n: TransactionCategory.all_objects.get_or_create(name=n, owner=u)[0] for n in
        ["Material de consumo", "Equipamentos", "Diárias e passagens", "Serviços de terceiros", "Repasse de verba"]}
fap, _ = Account.all_objects.get_or_create(name="Edital FAPITEC Inovação", owner=u, defaults=dict(currency=brl))
def tx(t, d, v, desc, c):
    Transaction.all_objects.create(owner=u, account=fap, type=t, date=d, reference_date=d.replace(day=1),
                                   amount=D(v), description=desc, category=cats[c], is_paid=True)
if not Transaction.all_objects.filter(account=fap).exists():
    tx("IN", date(2026,7,3), "30000", "Repasse FAPITEC – parcela única", "Repasse de verba")
    tx("EX", date(2026,7,15), "2380", "Vidrarias e pipetas", "Material de consumo")
    tx("EX", date(2026,8,6), "7900", "Centrífuga de bancada", "Equipamentos")
    tx("EX", date(2026,8,22), "380", "Diária – congresso em Aracaju", "Diárias e passagens")
    tx("EX", date(2026,9,10), "1200", "Manutenção de microscópio", "Serviços de terceiros")
    tx("EX", date(2026,10,2), "1640", "Reagentes para análise", "Material de consumo")
    tx("EX", date(2026,10,19), "920", "Passagem – reunião FAPITEC", "Diárias e passagens")
    tx("EX", date(2026,11,5), "650", "Análise laboratorial externa", "Serviços de terceiros")
    tx("EX", date(2026,11,12), "1120", "Luvas, ponteiras e tubos", "Material de consumo")
print("Dados carregados:", Transaction.all_objects.count(), "lançamentos")
