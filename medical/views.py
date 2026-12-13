from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import MedicalRecord
from .serializers import MedicalRecordSerializer
# create your views here.

@api_view(['GET', 'POST'])
def medical_list(request):
    if request.method == 'GET':
        records = MedicalRecord.objects.all()
        serializer = MedicalRecordSerializer(records, many=True)
        return Response(serializer.data)
    serializer = MedicalRecordSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def medical_detail(request, pk):
    try:
        record = MedicalRecord.objects.get(pk=pk)
    except MedicalRecord.DoesNotExist:
        return Response({"error": "Medical record not found"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = MedicalRecordSerializer(record)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = MedicalRecordSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        record.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
