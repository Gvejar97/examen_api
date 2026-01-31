from rest_framework import viewsets, permissions
from .models import Cliente, Proyecto, Tarea, SubTarea
from .serializers import ClienteSerializer, ProyectoSerializer, TareaSerializer, SubTareaSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    permission_classes = [permissions.IsAuthenticated]

class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    permission_classes = [permissions.IsAuthenticated]

class SubTareaViewSet(viewsets.ModelViewSet):
    queryset = SubTarea.objects.all()
    serializer_class = SubTareaSerializer
    permission_classes = [permissions.IsAuthenticated]

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAuthenticated]