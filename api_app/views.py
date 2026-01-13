from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from api_app.models import TaskApiModel
from api_app.serializers import TaskSerializers
from rest_framework import status

# Create your views here.pyth

class TaskListCreateView(APIView):

    def get(self,request):

        task = TaskApiModel.objects.all()

        serializer = TaskSerializers(task,many = True)

        return Response(serializer.data)
    
    def post(self,request):

        serializer = TaskSerializers(data = request.data)

        if serializer.is_valid():
            
            serializer.save()

            return Response(status=status.HTTP_200_OK)
        
        return Response(status=status.HTTP_404_NOT_FOUND)
    
class RetriveUpdateDelete(APIView):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskApiModel,id=id)

        serializer = TaskSerializers(task,many = False)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskApiModel,id = id)

        serializer = TaskSerializers(task,data = request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskApiModel,id=id)

        task.delete()

        return Response({"message":"object deleted successfully"},status=status.HTTP_200_OK)



