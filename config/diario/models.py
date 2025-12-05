from django.db import models

class Nutricionista(models.Model):
    nome = models.CharField(max_length=200)
    tel = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    crn = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nome


class Paciente(models.Model):
    nome = models.CharField(max_length=200)

    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro'),
    ]

    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, blank=True, null=True)
    peso = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    altura = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)

    nutricionista = models.ForeignKey(
        Nutricionista,
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nome


class Refeicao(models.Model):
    TIPO_CHOICES = [
        ('manha', 'Manhã'),
        ('tarde', 'Tarde'),
        ('noite', 'Noite'),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    periodo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    data = models.DateField()
    observacoes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.paciente.nome} - {self.get_periodo_display()} - {self.data}"


class AlimentoConsumido(models.Model):
    refeicao = models.ForeignKey(Refeicao, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    quantidade = models.CharField(max_length=100, blank=True, null=True)
    calorias = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return self.nome


class ComentarioNutri(models.Model):
    refeicao = models.ForeignKey(Refeicao, on_delete=models.CASCADE)
    texto = models.TextField()
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentário - {self.refeicao}"

