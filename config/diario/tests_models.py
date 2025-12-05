from django.test import TestCase
import datetime

from diario.models import Paciente, Refeicao

class RefeicaoModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.paciente = Paciente.objects.create(nome='Paciente de Teste')

    def test_criacao_refeicao_com_valores_padrao(self):
        hoje = datetime.date.today()
        refeicao = Refeicao.objects.create(
            paciente=self.paciente,
            periodo='manha',
            data=hoje
        )
        self.assertIsNone(refeicao.observacoes)
        self.assertIn(self.paciente.nome, str(refeicao))
        self.assertIn(str(hoje), str(refeicao))

    def test_refeicao_requer_associacao_a_paciente(self):
        refeicao = Refeicao.objects.create(
            paciente=self.paciente,
            periodo='tarde',
            data=datetime.date.today()
        )
        self.assertEqual(refeicao.paciente.nome, 'Paciente de Teste')
