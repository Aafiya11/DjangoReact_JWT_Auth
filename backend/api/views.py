from django.shortcuts import render
from . serializer import TokenObtainPairSerializer,RegisterSerializer
from rest_framework import generics
from . models import User
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import api_view,permission_classes
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
# Create your views here.

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class=TokenObtainPairSerializer


class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all()
    permission_classes=(AllowAny,)
    serializer_class=RegisterSerializer

@api_view(['GET'])
def get_routes(request):
     routes=['/api/v1/token/',
            '/api/v1/register/',
            '/api/v1/token/refresh/'               
            ]
     return Response(routes)

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def testEndPoint(request):
    if request.method=='GET':
        data=f"Congratulation {request.user},your API just responded to GET request"
        return Response({'response':data},status=status.HTTP_200_OK)
    elif request.method=='POST':
        text='HELLO'
        data=f"Congratulation {request.user},your API just responded to POST request"
        return Response({'response':data},status=status.HTTP_200_OK)
    return Response({},status.HTTP_400_BAD_REQUEST)
    
    
    



    



