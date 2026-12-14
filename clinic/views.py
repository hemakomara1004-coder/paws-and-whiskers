from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Clinic
from .serializers import ClinicSerializer

@api_view(['GET', 'POST'])
def clinic_list(request):
    if request.method == 'GET':
        clinics = Clinic.objects.all()
        serializer = ClinicSerializer(clinics, many=True)
        return Response(serializer.data)

    serializer = ClinicSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def clinic_detail(request, pk):
    try:
        clinic = Clinic.objects.get(pk=pk)
    except Clinic.DoesNotExist:
        return Response({"error": "Clinic not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ClinicSerializer(clinic)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ClinicSerializer(clinic, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        clinic.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)