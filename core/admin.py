from django.contrib import admin
from .models import Cliente, Proyecto, Tarea, SubTarea

admin.site.register(Cliente)
admin.site.register(Proyecto)
admin.site.register(Tarea)
admin.site.register(SubTarea)