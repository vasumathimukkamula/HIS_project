from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Citizen
from .serializers import CitizenSerializer

class CitizenCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CitizenSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(caseworker=request.user)
            return Response({"message": "Citizen created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView
from .models import Citizen
from .serializers import CitizenSerializer

class CitizenListView(ListAPIView):
    serializer_class = CitizenSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Citizen.objects.filter(caseworker=self.request.user)
