from rest_framework import serializers
from django.utils import timezone
from .models import Tarefa

class TarefaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tarefa
        fields = '__all__'
        read_only_fields = ['criada_em', 'data_conclusao']

    def validate_prazo(self, value):
        if value and value < timezone.now().date():
            raise serializers.ValidationError(
                "O prazo não pode ser uma data no passado."
            )
        return value
