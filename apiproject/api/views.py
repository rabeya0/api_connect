from django.shortcuts import render
from rest_framework.parsers import JSONParser
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from .models import *
from .serializers import *
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def student_list(request):
    if request.method == "GET":
        snippets = StudentModel.objects.all()
        serializer = StudentSerializer(snippets, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    

@csrf_exempt
def student_details(r,pk):
    student = StudentModel.objects.get(pk=pk)

    if r.method == "GET":
        serializer = StudentModel(student)
        return JsonResponse(serializer.data)
    
    if r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = StudentSerializer(student, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif r.method == "DELETE":
        student.delete()
        return HttpResponse(status=204)
    


@csrf_exempt
def teacher_list(request):
    if request.method == "GET":
        snippets = Teachermodel.objects.all()
        serializer = teacherSerializer(snippets, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = teacherSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    

@csrf_exempt
def teacher_details(r,pk):
    teacher = Teachermodel.objects.get(pk=pk)

    if r.method == "GET":
        serializer = Teachermodel(teacher)
        return JsonResponse(serializer.data)
    
    if r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = teacherSerializer(teacher, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif r.method == "DELETE":
        teacher.delete()
        return HttpResponse(status=204)    


@csrf_exempt
def doctor_list(request):
    if request.method == "GET":
        snippets = Doctormodel.objects.all()
        serializer = doctorSerializer(snippets, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = doctorSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    

@csrf_exempt
def doctor_details(r,pk):
    doctor = Doctormodel.objects.get(pk=pk)

    if r.method == "GET":
        serializer = Doctormodel(doctor)
        return JsonResponse(serializer.data)
    
    if r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = doctorSerializer(doctor, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif r.method == "DELETE":
        doctor.delete()
        return HttpResponse(status=204)    
    

@csrf_exempt
def patient_list(request):
    if request.method == "GET":
        snippets = Patientmodel.objects.all()
        serializer = patientSerializer(snippets, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = patientSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    

@csrf_exempt
def patient_details(r,pk):
    patient = Patientmodel.objects.get(pk=pk)


    if r.method == "GET":
        serializer = Patientmodel(patient)
        return JsonResponse(serializer.data)
    
    if r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = patientSerializer(patient, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif r.method == "DELETE":
        patient.delete()
        return HttpResponse(status=204)    
    


@csrf_exempt
def employee_list(request):
    if request.method == "GET":
        snippets = Employeemodel.objects.all()
        serializer = employeeSerializer(snippets, many=True)
        return JsonResponse(serializer.data, safe=False)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = employeeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    

@csrf_exempt
def employee_details(r,pk):
    student = Employeemodel.objects.get(pk=pk)

    if r.method == "GET":
        serializer = Employeemodel(student)
        return JsonResponse(serializer.data)
    
    if r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = employeeSerializer(student, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif r.method == "DELETE":
        student.delete()
        return HttpResponse(status=204)    