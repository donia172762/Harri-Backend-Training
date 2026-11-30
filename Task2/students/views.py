from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Students
from .serializers import StudentSerializer
from .serializers import StudentSerializer
from django.shortcuts import get_object_or_404
@api_view(['GET' , 'POST'])

def get_students(request):
    students = Students.objects.all()
    if request.method == 'GET':
       serializer = StudentSerializer(students, many=True)
       return Response(serializer.data)
    elif request.method == 'POST':
       serializer = StudentSerializer(data=request.data)

       if serializer.is_valid():
           student = serializer.save()
           student.refresh_from_db()
           return Response(serializer.data, status=201)

       return Response(serializer.errors, status=400)
def get_student_ages(request):
    students = Students.objects.all()
@api_view(['DELETE'])
def delete_student(request, id):
    student = get_object_or_404(Students, id=id)
    student.delete()
    return Response(status=204)

@api_view(['PUT'])
def update_student(request, id):
    student = get_object_or_404(Students, id=id)

    serializer = StudentSerializer(student, data=request.data)

    if serializer.is_valid():
        student = serializer.save()
        student.refresh_from_db()
        return Response(serializer.data, status=200)

    return Response(serializer.errors, status=400)
