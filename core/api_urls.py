from django.urls import path
from .views import (
    ListaTarefasAPIView,
    ContagemTarefasAPIView,
    DetalheTarefaAPIView,
    DuplicarTarefaAPIView
)

urlpatterns = [
    path('tarefas/', ListaTarefasAPIView.as_view()),
    path('tarefas/contagem/', ContagemTarefasAPIView.as_view()),
    path('tarefas/<int:pk>/', DetalheTarefaAPIView.as_view()),
    path('tarefas/<int:pk>/duplicar/', DuplicarTarefaAPIView.as_view()),
]
