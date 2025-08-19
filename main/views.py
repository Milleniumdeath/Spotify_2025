from datetime import timedelta
from django.core.exceptions import ValidationError
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .serializers import *
from .models import *
from rest_framework import status
from rest_framework.generics import get_object_or_404

# class SingerAPIView(APIView):

    # def get(self, request):
    #     singers = Singer.objects.all()
    #     serializer = SingerSerializer(singers, many=True)
    #     return Response(serializer.data)
    #
    # def post(self, request):
    #     serializer = SingerSerializer(data=request.data)
    #     if serializer.is_valid():
    #         serializer.save()
    #         response = {
    #             "success": True,
    #             "data": serializer.data
    #         }
    #         return Response(response, status=status.HTTP_201_CREATED)
    #     response = {
    #         "success": False,
    #         "data": serializer.errors
    #     }
    #     return Response(response, status=status.HTTP_400_BAD_REQUEST)

class SingerViewSet(ModelViewSet):
    queryset = Singer.objects.all()
    serializer_class = SingerSerializer

    # def get_serializer(self):
    #     if self.action == 'add_albom':
    #         return AlbomSerializer
    #     return self.serializer_class

    @action(detail=True, methods=['get'])
    def alboms(self, request, pk):
        singer = get_object_or_404(Singer, pk=pk)
        alboms = singer.albom_set.all()
        serializer = AlbomSerializer(alboms, many=True)
        return Response(serializer.data)
    # @action(detail=True, methods=['post'], url_path='add-actor')
    # def add_albom(self):



class AlbomViewSet(ModelViewSet):
            queryset = Albom.objects.all()
            serializer_class = AlbomSerializer

            @action(detail=True, methods=['get'])
            def singers(self, request, pk):
                albom  = get_object_or_404(Albom, pk=pk)
                singers = albom.singer_set.all()
                serializer = AlbomSerializer(albom, many=True)
                return Response(serializer.data)

class AlbomAPIView(APIView):

    def get(self, request):
        albom = Albom.objects.all()
        serializer = AlbomSerializer(albom, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AlbomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = {
                "success": True,
                "data": serializer.data
            }
            return Response(response, status=status.HTTP_201_CREATED)
        response = {
            "success": False,
            "data": serializer.errors
        }
        return Response(response, status=status.HTTP_400_BAD_REQUEST)

class SongAPIView(APIView):

    def get(self, request):
        songs = Song.objects.all()
        serializer = SongSerializer(songs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SongSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = {
                "success": True,
                "data": serializer.data
            }
            return Response(response, status=status.HTTP_201_CREATED)
        response = {
            "success": False,
            "data": serializer.errors
        }
        return Response(response, status=status.HTTP_400_BAD_REQUEST)



