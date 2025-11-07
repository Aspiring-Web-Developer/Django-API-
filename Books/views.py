from django.shortcuts import get_object_or_404
from .models import Book_Models
from .serializers import Book_serializer
from  rest_framework.response import Response
from rest_framework.views import APIView
from django.http import JsonResponse
from django.db.models import F
from django.db.models import Q
from django.http import HttpResponse

# Create your views here.

class Book_Api(APIView):
    def post(self,request):
        serializer=Book_serializer(data=request.data)
        if serializer.is_valid():
            print("valid")
            serializer.save()
        return Response ({"msg":"Data Saved", "data":serializer.data})
    
    def get(self,request):
        book=Book_Models.objects.all()
        print(book)
        serializer=Book_serializer(book,many=True)
        return Response(serializer.data)
    
class Book_Edit(APIView):
    def get(self,request,Book_id):
        book=get_object_or_404(Book_Models,id=Book_id)
        serialize=Book_serializer(book)
        return Response(serialize.data)
    
    def delete(self,request,Book_id):
        try:
           book=get_object_or_404(Book_Models,id=Book_id)
           book.delete()
           return Response("The data's Deleted")
        except Book_Models.DoesNotExist:
            return Response("The given Data Does not Exist")
        
    def put(self,request,Book_id):
        book=get_object_or_404(Book_Models,id=Book_id)
        serializer=Book_serializer(instance=book,data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response ({"msg":"Data ubdated","Data":serializer.data})

def filter_books(request):
#Get all books by a specific author — use filter() to retrieve books written by the given author.
    # book=Book_Models.objects.filter(author="Lokesh Kanagaraj")

#Get all books published after a particular year — use filter() with a comparison lookup.
    # book=Book_Models.objects.filter(published_year__lt=2020)

#Get books whose stock is less than their price — use F() expression for field-to-field comparison.
    # book=Book_Models.objects.filter(stock__lt=F('price'))

#Get all books except those written by a specific author — use exclude()
    # book=Book_Models.objects.exclude(author='Lokesh Kanagaraj')

#Get only the titles of all books — use values_list() with flat=True.
    # book=Book_Models.objects.values_list('title',flat=True)

#Get a unique list of authors — use values_list() with distinct().
    # book=Book_Models.objects.values_list('author',flat=True).distinct()


    # return HttpResponse (book)

#Get books within a given price range (min–max) — use filter() with range.
    # book=Book_Models.objects.filter(price__gt=200,price__lt=1000)

 #Get books that satisfy multiple conditions (e.g., price > 500 and stock > 10) — use Q() objects for combining filters.   

    # book=Book_Models.objects.filter(Q(price__lt=500,stock__gt=10))

#Update all book prices by increasing them 10% — use update() with F() arithmetic.

# def ubdate_price(self):
    
    
#     Book_Models.objects.filter().update(price=F('price')*1.10)
#     book=Book_Models.objects.all()
#     serialize=Book_serializer(book,many=True)
#     return JsonResponse(serialize.data,safe=False)

# Delete all books that have zero stock — use filter() + delete().

    #   book=Book_Models.objects.filter(stock__gt=25).delete()
    #   return JsonResponse({'msg':f'{book}deleted'})
    
    
#Get books ordered by price (ascending or descending) — use order_by().
    #   book=Book_Models.objects.order_by('-price')
    


#Get the latest 5 books based on published year — use order_by('-published_year')[:5].
    #   book=Book_Models.objects.order_by('-published_year')[:2]


#Search books by keyword in title — use filter() with icontains.
      book=Book_Models.objects.filter(title__icontains='vikram')
      serialize=Book_serializer(book,many=True)
      return JsonResponse(serialize.data,safe=False)