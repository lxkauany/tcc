from django.contrib import admin

# Register your models here.

from .models import AlimentoConsumido, ComentarioNutri, Nutricionista, Paciente, Refeicao

admin.site.register(Nutricionista)
admin.site.register(Paciente)
admin.site.register(Refeicao)
admin.site.register(AlimentoConsumido)
admin.site.register( ComentarioNutri)