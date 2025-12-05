from django.test import TestCase, Client
from django.urls import reverse
import datetime

from .models import Paciente, Refeicao

class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.paciente = Paciente.objects.create(nome='Paciente Teste')
        self.refeicao = Refeicao.objects.create(
            paciente=self.paciente,
            periodo='manha',
            data=datetime.date.today()
        )

    def test_listar_refeicoes_get(self):
        url = reverse('listar_refeicoes')
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertIn('minhas_refeicoes', resp.context)
        qs = resp.context['minhas_refeicoes']
        self.assertIn(self.refeicao, list(qs))

    def test_detalhe_refeicao_get(self):
        url = reverse('detalhe_refeicao', args=[self.refeicao.id])
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertIn('refeicao', resp.context)
        self.assertEqual(resp.context['refeicao'].id, self.refeicao.id)

    def test_adicionar_refeicao_get(self):
        url = reverse('adicionar_refeicao')
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertIn('pacientes', resp.context)

    def test_adicionar_refeicao_post_cria_refeicao(self):
        url = reverse('adicionar_refeicao')
        before = Refeicao.objects.count()
        data = {
            'tipo': 'tarde',
            'observacao': 'Criada via teste',
            'paciente': str(self.paciente.id)
        }
        resp = self.client.post(url, data)
        self.assertIn(resp.status_code, (200, 302))
        after = Refeicao.objects.count()
        self.assertEqual(after, before + 1)

    def test_alterar_refeicao_get(self):
        url = reverse('alterar_refeicao', args=[self.refeicao.id])
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertIn('refeicao', resp.context)
        self.assertIn('pacientes', resp.context)

    def test_alterar_refeicao_post_altera(self):
        url = reverse('alterar_refeicao', args=[self.refeicao.id])
        new_paciente = Paciente.objects.create(nome='Outro Paciente')
        data = {
            'tipo': 'noite',
            'observacao': 'Alterada via teste',
            'paciente': str(new_paciente.id)
        }
        resp = self.client.post(url, data)
        self.assertIn(resp.status_code, (200, 302))
        self.refeicao.refresh_from_db()
        self.assertEqual(self.refeicao.paciente.id, new_paciente.id)
        if hasattr(self.refeicao, 'observacoes'):
            self.assertEqual(self.refeicao.observacoes, 'Alterada via teste')
        elif hasattr(self.refeicao, 'observacao'):
            self.assertEqual(getattr(self.refeicao, 'observacao'), 'Alterada via teste')

    def test_excluir_refeicao_get(self):
        url = reverse('excluir_refeicao', args=[self.refeicao.id])
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertIn('refeicao', resp.context)

    def test_excluir_refeicao_post_deleta(self):
        url = reverse('excluir_refeicao', args=[self.refeicao.id])
        before = Refeicao.objects.count()
        resp = self.client.post(url, {})
        self.assertIn(resp.status_code, (200, 302))
        after = Refeicao.objects.count()
        self.assertEqual(after, before - 1)
