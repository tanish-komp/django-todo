from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Todo
from .serializers import TodoSerializer


@api_view(['GET'])
def get_all_todos():
    all_todos = Todo.objects.all()
    serializer = TodoSerializer(all_todos,many=True)

    return Response("ALL_TODOS" , serializer.data , status=200)


@api_view(['POST'])
def create_todos(request):
    
    serializer = TodoSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response("post created successfully" , serializer.data , status=200)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_todos( todo_id):

    try:
        current_todo = Todo.objects.get(id=todo_id)
    except Todo.DoesNotExist:
        return Response("todo with the given id doesnot exist")
    
    current_todo.delete()

    return Response("todo deleted successfully")
    
@api_view(['PUT'])
def update_todos(request , todo_id):

    current_todo = Todo.objects.get(id = todo_id)
    serializer = TodoSerializer(current_todo ,data = request.data, partial =True)

    if serializer.is_valid():
        serializer.save()
        return Response("todo updated successfully", serializer.data)
    
    return Response(serializer.errors)



