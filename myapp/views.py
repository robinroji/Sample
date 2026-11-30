from django.shortcuts import render,get_object_or_404
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view,permission_classes
from .models import Students
from .serializers  import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView,ListAPIView
from rest_framework.permissions import IsAuthenticated

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated 
from rest_framework.response import Response
from rest_framework import status
from .serializers import StudentSerializer 

from rest_framework.viewsets import ModelViewSet


class StudentViewSet(ModelViewSet):
      print('loged in')
      serializer_class = StudentSerializer
      queryset = Students.objects.all()

## ********. Function Based API View.  *****************

# @api_view (['GET','POST'])
# def students_list (request):
#   if request.method == 'GET':
#     students = Students.objects.all()
#     serializer = StudentSerializer(students,many=True)
#     return Response(serializer.data)
#   elif request.method == 'POST':
#     serializer = StudentSerializer(data = request.data)
#     if serializer.is_valid():
#       serializer.save()
#       return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# @api_view(['PUT','DELETE','GET'])
# def student_detail(request,id):
#   try:
#     student = Students.objects.get(id=id)
#   except Students.DoesNotExist:
#     return Response({'error':'student not found '},status=status.HTTP_404_NOT_FOUND)
#   if request.method == 'GET':

#     try:
#       serializer = StudentSerializer(student)
#       return Response(serializer.data)
#     except Exception as e:
#         print('errror is',e)
#   elif request.method == 'PUT':
#     serializer = StudentSerializer(student,data = request.data)
#     if serializer.is_valid():
#       serializer.save()
#       return Response(serializer.data)
#     return Response(serializer.errors,status = status.HTTP_400_BAD_REQUEST)
#   elif request.method == 'DELETE':
#     student.delete()
#     return Response({'message':'Student deleted successfully'},status = status.HTTP_200_OK)

  ##********   !Class Based API View    **********
# class StudentAPIView(APIView):
    

#   def get(self,request,pk = None):
#       if pk:
#           student = get_object_or_404(Students,pk= pk)
#           serializer =StudentSerializer(student)
#           return Response(serializer.data)

#       students = Students.objects.all()
#       serializer = StudentSerializer(students,many=True)
#       return Response(serializer.data)

#   def post(self,request):
#       serialiser = StudentSerializer(data=request.data)
#       if serialiser.is_valid():
#           serialiser.save()
#           return Response(
#               serialiser.data,
#               status=status.HTTP_201_CREATED
#           )
#       return Response(
#           serialiser.errors,
#           status = status.HTTP_400_BAD_REQUEST
#       )

#   def put (self,request,pk):
#       employee = get_object_or_404(Students,pk=pk)
#       serializer = StudentSerializer(
#           employee,
#           data = request.data
#       )
#       if serializer.is_valid():
#         serializer.save()
#         return Response(
#             serializer.errors,
#             status =status.HTTP_400_BAD_REQUEST
#         )

#   def delete(self,request,pk):
#       student = get_object_or_404(Students,pk=pk)
#       student.delete()
#       return Response({
#           'message':'Student deleted successfully',},
#           status = status.HTTP_200_OK
#       )

#              !Generic Api view

# class StudentListCreateView(ListCreateAPIView):
#       queryset = Students.objects.all()
#       serializer_class = StudentSerializer

# class StudentDetailview(RetrieveUpdateDestroyAPIView):
#         queryset = Students.objects.all()
#         serializer_class = StudentSerializer


# class StudentListView(ListAPIView):
#        serializer_class = StudentSerializer

#        def get_queryset(self):
#               course = self.request.query_params.get('department')

#               if course:
#                      return Students.objects.filter(department=course)
#               return Students.objects.all()


# @api_view(['POST'])
# def login_view(request):
#        userName = request.data.get('username')
#        password = request.data.get('password')
#        print(password)

#        user = authenticate (username =userName,password = password)
#        if user:
#               token, created = Token.objects.get_or_create(user=user)
#               return Response({
#                      'token':token.key
#               })
#        return Response ({
#               'error':'Invalid Credentials'

#        })

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def profile(request):
#        return Response({
#               'username': request.user.username
#        })




# @api_view(['GET', 'POST', 'PUT', 'DELETE'])
# @permission_classes([IsAuthenticated]) 
# def student_api(request, pk=None): 
#         print('hi') 
#         # GET - Read all students     
#         if request.method == 'GET':  
#                 students = Students.objects.all()   
#                 serializer = StudentSerializer(students, many=True)   
#                 return Response(serializer.data)       
#         # POST - Create student     
#         elif request.method == 'POST': 
#             serializer = StudentSerializer(data=request.data) 
#             if serializer.is_valid():       
#                 serializer.save()  
#                 return Response(serializer.data, status=status.HTTP_201_CREATED)    
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  
#         # PUT - Update student  
#         elif request.method == 'PUT':  
#             try:             
#                 student = Students.objects.get(id=pk)    
#             except Students.DoesNotExist:         
#                 return Response({"error": "Student not found"}, status=404)    
#                 serializer = StudentSerializer(student, data=request.data)  
#                 if serializer.is_valid():        
#                     serializer.save()    
#                     return Response(serializer.data)    
#                 return Response(serializer.errors, status=400)    
#         # DELETE - Delete student  
#         elif request.method == 'DELETE':
#             try:      
#                 student = Students.objects.get(id=pk) 
#             except Students.DoesNotExist:          
#                return Response({"error": "Student not found"}, status=404)    
#             student.delete()    
#             return Response({"message": "Student deleted"}, status=204)





# #    !TOKENS
# # {"refresh":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc5NjEwOTAwNywiaWF0IjoxNzk2MDIyNjA3LCJqdGkiOiI4OWFlN2EzYzc0ZTY0ODkwYmFhMzk4MmI1ZmM4YjU4MCIsInVzZXJfaWQiOiIyIn0.CTeNjufdJKaMhBRcBBvtkGlqlYfqrejWbKdNZvBg-vQ",
# #  "access":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzk2MDIyNzI3LCJpYXQiOjE3OTYwMjI2MDcsImp0aSI6IjdkMzQ4NjZlNDcyMjRmMjU4MzZmMThlNDM4ZGQ5ODZlIiwidXNlcl9pZCI6IjIifQ.ogqZEu8X26Y4vk4O0b2Ol7vdHFoHHE3Eeez6uspidcI"}

