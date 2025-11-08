from django.http import JsonResponse,HttpResponse
from .models import Student_Models
from .serializers import Student_Serializers
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.db.models import Sum,Min,Max,Avg,Count,F,Q
# Create your views here.
class Student_API(APIView):
    def post(self,request):
        serialize=Student_Serializers(data=request.data)
        print(serialize)
        if serialize.is_valid():
            print("Valid")
            serialize.save()
        return Response ({'msg':'DataSaved','Data':serialize.data})
    def get(self,request):
        stu=Student_Models.objects.all()
        serialize=Student_Serializers(stu,many=True)
        
        return Response(serialize.data)
    
class Student_Edit(APIView):
    def get(self,request,stu_id):
        stu=get_object_or_404(Student_Models,id=stu_id)
        serialize=Student_Serializers(stu)

        return Response (serialize.data)
    
    def delete(self,request,stu_id):
        try:
           stu=get_object_or_404(Student_Models,id=stu_id)
           stu.delete()
           Response ("Data Deleted")
        except Student_Models.DoesNotExist:

           return Response("The given data has been deleted")
    def put(self,request,stu_id):
        stu=get_object_or_404(Student_Models,id=stu_id)
        serialize=Student_Serializers(instance=stu,data=request.data)
        if serialize.is_valid():
            serialize.save()
        
        return Response({"msg":"Ubdated",'data':serialize.data})
    

#ANNOTATE


def Annotate(self):
#Get total marks per department — values('department').annotate(total_marks=Sum('marks')).
    #   stu=Student_Models.objects.values('department').annotate(total=Sum('marks'))
    #   print(stu)
    #   return JsonResponse (list(stu),safe=False)

#Get average marks per department — values('department').annotate(avg_marks=Avg('marks')).

    #   stu=Student_Models.objects.values('department').annotate(total=Avg('marks'))
    #   print(stu)
    #   return JsonResponse(list(stu),safe=False)

#Get count of students per department — values('department').annotate(student_count=Count('id')).
        # stu=Student_Models.objects.values('department').annotate(count=Count('id'))
        # print(stu)
        # return JsonResponse(list(stu),safe=False)

#Find total attendance percentage per year — values('year').annotate(total_attendance=Sum('attendance')).
        # stu=Student_Models.objects.values('year').annotate(find=Avg('attendance'))
        # print(stu)
        # return JsonResponse(list(stu),safe=False)

#Find highest marks scored in each department — values('department').annotate(max_marks=Max('marks')).
        #   stu=Student_Models.objects.values('department').annotate(high=Max('marks'))
        #   print(stu)
        #   return JsonResponse(list(stu),safe=False)

#Get number of students having attendance greater than marks — use filter(attendance__gt=F('marks')).
            #  stu=Student_Models.objects.filter(attendance__gt=F('marks'))
            #  print(stu)
            #  serialize=Student_Serializers(stu,many=True)
            #  return JsonResponse (serialize.data,safe=False)

#Add a new calculated field ‘extra_marks’ as marks + 10 for all students — annotate(extra_marks=F('marks') + 10).
            # stu=Student_Models.objects.values('department').annotate(extra=F('marks')-24)
            # print(stu)
            # return JsonResponse(list(stu),safe=False)

#Get total marks for each student and sort descending by that total — annotate(total=Sum('marks')).order_by('-total').
            #   stu=Student_Models.objects.values('department').annotate(total=Sum('marks')).order_by('total')
            #   print(stu)
            #   return JsonResponse(list(stu),safe=False)


#Find students per department and year (group by two fields) — values('department', 'year').annotate(count=Count('id')).

              stu=Student_Models.objects.values('department','year').annotate(count=Count('id'))
              print(stu)
              return JsonResponse(list(stu),safe=False)