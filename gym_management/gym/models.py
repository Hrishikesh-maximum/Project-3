from django.db import models
from django.core.validators import MinValueValidator


class Membership(models.Model):
    name = models.CharField(max_length=100, unique=True)
    duration_months = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return str(self.name)


class Members(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
    )
    city = models.CharField(max_length=100)
    membership = models.ForeignKey(
        Membership,
        on_delete=models.PROTECT,
        related_name="members",
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "member"
        verbose_name_plural = "members"

    def __str__(self):
        return str(self.name)