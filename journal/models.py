from django.db import models
from django.contrib.auth.models import User

class Trade(models.Model):
    ASSET_CHOICES = [('BTC', 'Bitcoin'), ('ETH', 'Ethereum'), ('AAPL', 'Apple'), ('TSLA', 'Tesla')]
    TYPE_CHOICES = [('Long', 'Long'), ('Short', 'Short')]
    STRATEGY_CHOICES = [('Swing', 'Swing Trade'), ('Scalp', 'Scalping'), ('Day', 'Day Trade')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    asset = models.CharField(max_length=10, choices=ASSET_CHOICES)
    trade_type = models.CharField(max_length=5, choices=TYPE_CHOICES)
    entry_price = models.FloatField()
    exit_price = models.FloatField()
    position_size = models.FloatField()
    date = models.DateField()
    strategy = models.CharField(max_length=20, choices=STRATEGY_CHOICES, blank=True, null=True)

    def profit_loss(self):
        return (self.exit_price - self.entry_price) * self.position_size if self.trade_type == 'Long' else (self.entry_price - self.exit_price) * self.position_size

    def __str__(self):
        return f"{self.asset} {self.trade_type} {self.date}"