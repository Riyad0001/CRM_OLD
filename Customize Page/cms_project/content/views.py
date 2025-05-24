from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.views import APIView
from .models import PageContent
from .serializers import PageContentSerializer

class PageContentViewSet(viewsets.ModelViewSet):
    queryset = PageContent.objects.all()
    serializer_class = PageContentSerializer



class MakeEditabale(APIView):
    content=PageContent.objects.all()
    seralizerclass=