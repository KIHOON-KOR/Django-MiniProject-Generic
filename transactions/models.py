from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import Account

User = get_user_model()


class Transaction(models.Model):
    CATEGORY_CHOICES = [
        ('food', '식비'),
        ('transport', '교통'),
        ('shopping', '쇼핑'),
        ('income', '수입'),
        ('etc', '기타'),
    ]

    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="transactions")
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    amount = models.IntegerField()  # +면 입금, -면 출금
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    memo = models.CharField(max_length=255, blank=True)

    transacted_at = models.DateTimeField()  # 거래 발생 시각

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-transacted_at"]

    def __str__(self):
        return f"{self.account} / {self.amount}"
