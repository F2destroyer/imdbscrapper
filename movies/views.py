from rest_framework import viewsets, mixins
from rest_framework.response import Response
from .models import Filme
from .serializers import FilmeSerializer

class FilmeViewSet(viewsets.ModelViewSet):
    queryset = Filme.objects.all()
    serializer_class = FilmeSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset().order_by('-popularidade')[:20]
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
