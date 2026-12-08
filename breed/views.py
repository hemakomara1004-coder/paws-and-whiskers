from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Breed
from .serializers import BreedSerializer


@api_view(['GET', 'POST'])
def breed_list(request):
    if request.method == 'GET':
        breeds = Breed.objects.all()
        serializer = BreedSerializer(breeds, many=True)
        return Response(serializer.data)

    serializer = BreedSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def breed_detail(request, pk):
    try:
        breed = Breed.objects.get(pk=pk)
    except Breed.DoesNotExist:
        return Response(
            {"error": "Breed not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = BreedSerializer(breed)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = BreedSerializer(breed, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        breed.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
