from datetime import datetime, timedelta
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment
from .serializers import AppointmentSerializer
from user.models import User
from notification.models import Notification
from availability.models import Availability

#create your views here
def send_appointment_notification(appointment, message, notification_type):
    Notification.objects.create(
        user=appointment.user,
        animal=appointment.animal,
        appointment=appointment,
        notification_type=notification_type,
        message=message
    )

    doctor_user = User.objects.filter(email=appointment.doctor.email).first()

    if doctor_user:
        Notification.objects.create(
            user=doctor_user,
            animal=appointment.animal,
            appointment=appointment,
            notification_type=notification_type,
            message=message
        )


def is_within_availability(doctor, appointment_date, appointment_time, duration, is_online):
    if not appointment_time:
        return False

    appointment_start = datetime.combine(appointment_date, appointment_time)
    appointment_end = appointment_start + timedelta(minutes=duration)

    availability_records = Availability.objects.filter(
        doctor=doctor,
        available_date=appointment_date,
        is_available=True,
        is_online=is_online
    )

    for availability in availability_records:
        available_start = datetime.combine(appointment_date, availability.start_time)
        available_end = datetime.combine(appointment_date, availability.end_time)

        if appointment_start >= available_start and appointment_end <= available_end:
            return True

    return False


def has_slot_conflict(doctor, appointment_date, appointment_time, duration, exclude_id=None):
    if not appointment_time:
        return False

    start = datetime.combine(appointment_date, appointment_time)
    end = start + timedelta(minutes=duration)

    appointments = Appointment.objects.filter(
        doctor=doctor,
        appointment_date=appointment_date,
        status__in=['pending', 'confirmed', 'Pending', 'Confirmed']
    )

    if exclude_id:
        appointments = appointments.exclude(id=exclude_id)

    for existing in appointments:
        if existing.appointment_time:
            existing_start = datetime.combine(existing.appointment_date, existing.appointment_time)
            existing_end = existing_start + timedelta(minutes=existing.service.duration)

            if start < existing_end and end > existing_start:
                return True

    return False


@api_view(['GET', 'POST'])
def appointment_list(request):
    if request.method == 'GET':
        appointments = Appointment.objects.all()
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)

    serializer = AppointmentSerializer(data=request.data)

    if serializer.is_valid():
        data = serializer.validated_data

        if not data.get('appointment_time'):
            return Response({"error": "Appointment time is required."}, status=status.HTTP_400_BAD_REQUEST)

        if data['service'].duration <= 0:
            return Response({"error": "Service duration must be greater than zero."}, status=status.HTTP_400_BAD_REQUEST)

        is_online = data.get('is_online', False)

        if not is_within_availability(data['doctor'], data['appointment_date'], data['appointment_time'], data['service'].duration, is_online):
            return Response({"error": "This doctor is not available for the selected date and time."}, status=status.HTTP_400_BAD_REQUEST)

        if has_slot_conflict(data['doctor'], data['appointment_date'], data['appointment_time'], data['service'].duration):
            return Response({"error": "This doctor is already booked for this time slot."}, status=status.HTTP_400_BAD_REQUEST)

        appointment = serializer.save()

        message = f"Appointment booked with {appointment.doctor.doctor_name} on {appointment.appointment_date} at {appointment.appointment_time}."
        send_appointment_notification(appointment, message, 'Appointment Booked')

        return Response(AppointmentSerializer(appointment).data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def appointment_detail(request, pk):
    try:
        appointment = Appointment.objects.get(pk=pk)
    except Appointment.DoesNotExist:
        return Response({"error": "Appointment not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(AppointmentSerializer(appointment).data)

    elif request.method == 'PUT':
        serializer = AppointmentSerializer(appointment, data=request.data, partial=True)

        if serializer.is_valid():
            data = serializer.validated_data

            doctor = data.get('doctor', appointment.doctor)
            appointment_date = data.get('appointment_date', appointment.appointment_date)
            appointment_time = data.get('appointment_time', appointment.appointment_time)
            service = data.get('service', appointment.service)
            is_online = data.get('is_online', appointment.is_online)

            if appointment_time and service.duration <= 0:
                return Response({"error": "Service duration must be greater than zero."}, status=status.HTTP_400_BAD_REQUEST)

            if appointment_time and not is_within_availability(doctor, appointment_date, appointment_time, service.duration, is_online):
                return Response({"error": "This doctor is not available for the selected date and time."}, status=status.HTTP_400_BAD_REQUEST)

            if appointment_time and has_slot_conflict(doctor, appointment_date, appointment_time, service.duration, appointment.id):
                return Response({"error": "This doctor is already booked for this time slot."}, status=status.HTTP_400_BAD_REQUEST)

            old_date = appointment.appointment_date
            old_time = appointment.appointment_time

            serializer.save()

            if old_date != appointment.appointment_date or old_time != appointment.appointment_time:
                message = f"Appointment rescheduled to {appointment.appointment_date} at {appointment.appointment_time}."
                send_appointment_notification(appointment, message, 'Appointment Rescheduled')

            return Response(AppointmentSerializer(appointment).data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        return Response({"error": "Appointments should be cancelled instead of deleted."}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(['POST'])
def cancel_appointment(request, pk):
    try:
        appointment = Appointment.objects.get(pk=pk)
    except Appointment.DoesNotExist:
        return Response({"error": "Appointment not found"}, status=status.HTTP_404_NOT_FOUND)

    if appointment.status.lower() == 'cancelled':
        return Response({"error": "Appointment is already cancelled."}, status=status.HTTP_400_BAD_REQUEST)

    reason = request.data.get('cancellation_reason', '').strip()
    cancelled_by = request.data.get('cancelled_by', '')

    if cancelled_by not in ['User', 'Doctor']:
        return Response({"error": "cancelled_by must be User or Doctor."}, status=status.HTTP_400_BAD_REQUEST)

    appointment.status = 'cancelled'
    appointment.cancellation_reason = reason
    appointment.cancelled_by = cancelled_by
    appointment.cancelled_at = timezone.now()
    appointment.save()

    message = f"Appointment on {appointment.appointment_date} at {appointment.appointment_time} was cancelled. Reason: {reason}"
    send_appointment_notification(appointment, message, 'Appointment Cancelled')

    return Response(AppointmentSerializer(appointment).data)
