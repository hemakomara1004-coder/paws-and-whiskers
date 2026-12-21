from datetime import datetime, timedelta
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Availability
from .serializers import AvailabilitySerializer
from appointment.models import Appointment
from service.models import Service
#create your views here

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


@api_view(['GET'])
def available_slots(request):
    doctor_id = request.query_params.get('doctor_id')
    selected_date = request.query_params.get('date')
    service_id = request.query_params.get('service_id')
    is_online_value = request.query_params.get('is_online', 'false').lower()

    if not doctor_id or not selected_date or not service_id:
        return Response(
            {"error": "doctor_id, date and service_id are required."},
            status=status.HTTP_400_BAD_REQUEST
        )

    if is_online_value not in ['true', 'false']:
        return Response(
            {"error": "is_online must be true or false."},
            status=status.HTTP_400_BAD_REQUEST
        )

    is_online = is_online_value == 'true'

    try:
        appointment_date = datetime.strptime(selected_date, '%Y-%m-%d').date()
        service = Service.objects.get(pk=service_id)
    except ValueError:
        return Response(
            {"error": "Invalid date format. Use YYYY-MM-DD."},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Service.DoesNotExist:
        return Response(
            {"error": "Service not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    if service.duration <= 0:
        return Response(
            {"error": "Service duration must be greater than zero."},
            status=status.HTTP_400_BAD_REQUEST
        )

    availability_records = Availability.objects.filter(
        doctor_id=doctor_id,
        available_date=appointment_date,
        is_available=True,
        is_online=is_online
    )

    booked_appointments = Appointment.objects.filter(
        doctor_id=doctor_id,
        appointment_date=appointment_date,
        status__in=['pending', 'confirmed', 'Pending', 'Confirmed']
    )

    slots = []

    for availability in availability_records:
        current_time = datetime.combine(
            appointment_date,
            availability.start_time
        )
        end_time = datetime.combine(
            appointment_date,
            availability.end_time
        )

        while current_time + timedelta(minutes=service.duration) <= end_time:
            slot_end = current_time + timedelta(minutes=service.duration)
            is_booked = False

            for appointment in booked_appointments:
                if appointment.appointment_time:
                    booked_start = datetime.combine(
                        appointment_date,
                        appointment.appointment_time
                    )
                    booked_end = booked_start + timedelta(
                        minutes=appointment.service.duration
                    )

                    if current_time < booked_end and slot_end > booked_start:
                        is_booked = True
                        break

            slots.append({
                "start_time": current_time.strftime('%H:%M:%S'),
                "end_time": slot_end.strftime('%H:%M:%S'),
                "status": "Booked / Not Available" if is_booked else "Available"
            })

            current_time = slot_end

    return Response(slots)
