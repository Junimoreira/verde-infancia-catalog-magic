from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    categoria = models.CharField(max_length=100, choices=[
        ('brinquedos', 'Brinquedos Educativos'),
        ('materiais', 'Materiais Escolares'),
        ('jogos', 'Jogos de Raciocínio')
    ])

    def __str__(self):
        return self.nome

