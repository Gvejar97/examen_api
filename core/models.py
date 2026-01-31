from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

class Proyecto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='proyectos')
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    @property
    def progreso(self):
        total = self.tareas.count()
        if total == 0:
            return 0
        completadas = self.tareas.filter(completada=True).count()
        return (completadas / total) * 100

    def __str__(self):
        return self.nombre

class Tarea(models.Model):
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='tareas')
    titulo = models.CharField(max_length=100)
    completada = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo

class SubTarea(models.Model):
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='subtareas')
    descripcion = models.CharField(max_length=200)
    completada = models.BooleanField(default=False)