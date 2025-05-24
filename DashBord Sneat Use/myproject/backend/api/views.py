from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

class DashboardStatsView(APIView):
    def get(self, request):
        return Response({
            "users": 150,
            "sales": 4200,
            "visits": 1300,
        })
