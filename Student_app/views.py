from django.shortcuts import render
from Student_app.models import StudentDB, Contacts
from Student_app.serializers import Student_serializer, Contact_serializer
from django.http.response import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Count


@csrf_exempt
def StudentAPI(request, id=0):

    if request.method == "GET":

        if id == 0:

            students = StudentDB.objects.all()
            course = request.GET.get('course')
            if course:
                students = students.filter(Course=course)
            age = request.GET.get('age')
            if age:
                students = students.filter(Age__gt=age)
            name = request.GET.get('name')
            if name:
                students = students.filter(Name__icontains=name)

            serializer = Student_serializer(students, many=True)
            return JsonResponse(serializer.data, safe=False)

        else:
            student = StudentDB.objects.get(Student_id=id)
            serializer = Student_serializer(student)
            return JsonResponse(serializer.data, safe=False)



    elif request.method == "POST":

        data = JSONParser().parse(request)
        serializer = Student_serializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Student Added Successfully", safe=False)

        return JsonResponse("Failed to Add", safe=False)

    elif request.method == "PUT":

        data = JSONParser().parse(request)
        student = StudentDB.objects.get(Student_id=data['Student_id'])

        serializer = Student_serializer(student, data=data)

        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Student Updated", safe=False)

        return JsonResponse("Update Failed", safe=False)


    elif request.method == "DELETE":

        student = StudentDB.objects.get(Student_id=id)
        student.delete()

        return JsonResponse("Student Deleted", safe=False)

@csrf_exempt
def course_student_count(request):

    if request.method == "GET":

        data = StudentDB.objects.values('Course').annotate(total_students=Count('Course'))

        result = []

        for i in data:
            result.append({
                "Course": i['Course'],
                "Total Students": i['total_students']
            })

        return JsonResponse(result, safe=False)



@csrf_exempt
def check_mobile(request):

    if request.method == "POST":

        data = JSONParser().parse(request)

        mobile = data.get('mobile_number')

        if Contacts.objects.filter(mobile_number=mobile).exists():

            return JsonResponse("Mobile number already registered", safe=False)

        else:

            return JsonResponse("Mobile number not found", safe=False)
