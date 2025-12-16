from django.db import models
from django.utils import timezone

class Tarefa(models.Model):

    PRIORIDADE_CHOICES = [
        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),
    ]

    titulo = models.CharField(max_length=200)

    descricao = models.TextField(blank=True, null=True)

    prioridade = models.CharField(
        max_length=10,
        choices=PRIORIDADE_CHOICES,
        default='media'
    )

    prazo = models.DateField(blank=True, null=True)

    concluida = models.BooleanField(default=False)

    criada_em = models.DateTimeField(auto_now_add=True)

    data_conclusao = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.concluida and self.data_conclusao is None:
            self.data_conclusao = timezone.now()
        if not self.concluida:
            self.data_conclusao = None

        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo
