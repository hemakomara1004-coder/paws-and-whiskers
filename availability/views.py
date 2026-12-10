from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Availability
from .serializers import AvailabilitySerializer


@api_view(['GET', 'POST'])
def availability_list(request):

    if request.method == 'GET':
        availability = Availability.objects.all()
        serializer = AvailabilitySerializer(availability, many=True)
        return Response(serializer.data)

    serializer = AvailabilitySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def availability_detail(request, pk):

    try:
        availability = Availability.objects.get(pk=pk)
    except Availability.DoesNotExist:
        return Response(
            {"error": "Availability not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = AvailabilitySerializer(availability)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = AvailabilitySerializer(availability, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        availability.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)