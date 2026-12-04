import random
import secrets

from django.shortcuts import render
from django.conf import settings
from django.core.mail import send_mail
from django.core.cache import cache
from django.contrib.auth.hashers import check_password

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .serializers import UserSerializer, UserProfileSerializer
from .models import User, UserToken


def home(request):
    return render(request, "home.html")


@api_view(['POST'])
def register(request):
    serializer = UserSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            "message": "Registration successful!",
            "user": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response({
            "error": "Email and password are required."
        }, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            "error": "Invalid email or password."
        }, status=status.HTTP_401_UNAUTHORIZED)

    if not check_password(password, user.password):
        return Response({
            "error": "Invalid email or password."
        }, status=status.HTTP_401_UNAUTHORIZED)

    token = secrets.token_hex(32)

    UserToken.objects.create(
        user=user,
        token=token
    )

    return Response({
        "message": "Login successful!",
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone": user.phone
        }
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
def forgot_password(request):
    email = request.data.get('email')

    if not email:
        return Response({
            "error": "Email is required."
        }, status=status.HTTP_400_BAD_REQUEST)

    try:
        User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            "error": "No account found with this email."
        }, status=status.HTTP_404_NOT_FOUND)

    otp = str(random.randint(100000, 999999))

    cache.set(f"password_reset_{email}", otp, timeout=300)

    send_mail(
        'Paws and Whiskers - Password Reset OTP',
        f'Your password reset OTP is {otp}. It is valid for 5 minutes.',
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )

    return Response({
        "message": "OTP sent successfully to your email."
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request, user_id):

    print("Authenticated User ID:", request.user.id)
    print("Dashboard URL User ID:", user_id)

    if request.user.id != user_id:
        return Response({
            "error": "You cannot access another user's dashboard."
        }, status=status.HTTP_403_FORBIDDEN)

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({
            "error": "User not found."
        }, status=status.HTTP_404_NOT_FOUND)

    return Response({
        "message": f"Welcome to Paws and Whiskers, {user.username}!",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone": user.phone
        }
    }, status=status.HTTP_200_OK)


@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def profile(request, user_id):

    if request.user.id != user_id:
        return Response({
            "error": "You cannot access another user's profile."
        }, status=status.HTTP_403_FORBIDDEN)

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({
            "error": "User not found."
        }, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = UserProfileSerializer(user)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    serializer = UserProfileSerializer(
        user,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response({
            "message": "Profile updated successfully!",
            "user": serializer.data
        }, status=status.HTTP_200_OK)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.auth.delete()

    return Response({
        "message": "Logout successful!"
    }, status=status.HTTP_200_OK)
@api_view(['POST'])
def reset_password(request):

    email = request.data.get('email')
    otp = request.data.get('otp')
    new_password = request.data.get('new_password')

    if not email or not otp or not new_password:
        return Response({
            "error": "Email, OTP and new password are required."
        }, status=status.HTTP_400_BAD_REQUEST)

    if len(new_password) < 8:
        return Response({
            "error": "Password must contain at least 8 characters."
        }, status=status.HTTP_400_BAD_REQUEST)

    saved_otp = cache.get(f"password_reset_{email}")

    if not saved_otp or saved_otp != otp:
        return Response({
            "error": "Invalid or expired OTP."
        }, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            "error": "User not found."
        }, status=status.HTTP_404_NOT_FOUND)

    from django.contrib.auth.hashers import make_password

    user.password = make_password(new_password)
    user.save()

    cache.delete(f"password_reset_{email}")

    return Response({
        "message": "Password reset successful!"
    }, status=status.HTTP_200_OK)