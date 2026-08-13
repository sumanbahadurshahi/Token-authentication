from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes
)

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response


# -------------------------
# HOME
# -------------------------

@api_view(['GET'])
def home(request):

    return Response({
        "message": "Welcome to Token Authentication API"
    })


# -------------------------
# USER PROFILE
# -------------------------

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def profile(request):

    return Response({
        "message": "Welcome to your profile",
        "username": request.user.username,
        "email": request.user.email,
        "is_staff": request.user.is_staff
    })


# -------------------------
# ADMIN PANEL
# -------------------------

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAdminUser])
def admin_panel(request):

    return Response({
        "message": "Welcome to Admin Panel",
        "username": request.user.username,
        "is_staff": request.user.is_staff
    })