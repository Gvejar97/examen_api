from rest_framework import serializers
from .models import Cliente, Proyecto, Tarea, SubTarea

class SubTareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubTarea
        fields = '__all__'

class TareaSerializer(serializers.ModelSerializer):
    subtareas = SubTareaSerializer(many=True, read_only=True)
    class Meta:
        model = Tarea
        fields = '__all__'

class ProyectoSerializer(serializers.ModelSerializer):
    
    tareas = TareaSerializer(many=True, read_only=True)
    
    progreso = serializers.SerializerMethodField()

    class Meta:
        model = Proyecto
        fields = ['id', 'nombre', 'cliente', 'progreso', 'tareas']

    def get_progreso(self, obj):
        tareas = obj.tareas.all()
        if not tareas.exists():
            return 0.0
        
        completadas = tareas.filter(completada=True).count()
        total_tareas = tareas.count()
        
        porcentaje = (completadas / total_tareas) * 100
        return round(porcentaje, 2)

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'