from django.contrib import admin
from .models import Tarefa

@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'titulo',
        'prioridade',
        'concluida',
        'prazo',
        'criada_em',
        'data_conclusao',
    )
