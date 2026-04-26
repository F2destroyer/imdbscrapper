from rest_framework import serializers
from .models import Filme

class FilmeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Filme
        fields = '__all__'

    def to_representation(self, instance):
        return {
            "Title": instance.titulo,
            "Ranking": instance.popularidade,
            "Year": instance.data_lancamento,
            "Duration": instance.duracao,
            "Age Rating": instance.classificacao,
            "IMDb Rating": instance.nota,
            "Vote Count": instance.contagem_votos,
        }
