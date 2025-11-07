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

from django.db.models import Min,Max,Count,Avg,Sum

def filter_books(request):
#Get all books by a specific author — use filter() to retrieve books written by the given author.
    # book=Book_Models.objects.filter(author="Lokesh Kanagaraj")
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

#Get all books published after a particular year — use filter() with a comparison lookup.
    # book=Book_Models.objects.filter(published_year__lt=2020)
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

#Get books whose stock is less than their price — use F() expression for field-to-field comparison.
    # book=Book_Models.objects.filter(stock__lt=F('price'))
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

#Get all books except those written by a specific author — use exclude()
    # book=Book_Models.objects.exclude(author='Lokesh Kanagaraj')
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

#Get only the titles of all books — use values_list() with flat=True.
    # book=Book_Models.objects.values_list('title',flat=True)
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

#Get a unique list of authors — use values_list() with distinct().
    # book=Book_Models.objects.values_list('author',flat=True).distinct()
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)


    # return HttpResponse (book)

#Get books within a given price range (min–max) — use filter() with range.
    # book=Book_Models.objects.filter(price__gt=200,price__lt=1000)
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

 #Get books that satisfy multiple conditions (e.g., price > 500 and stock > 10) — use Q() objects for combining filters.   

    # book=Book_Models.objects.filter(Q(price__lt=500,stock__gt=10))
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)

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
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)
    


#Get the latest 5 books based on published year — use order_by('-published_year')[:5].
    #   book=Book_Models.objects.order_by('-published_year')[:2]
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)


#Search books by keyword in title — use filter() with icontains.
    #   book=Book_Models.objects.filter(title__icontains='vikram')
    #   serialize=Book_serializer(book,many=True)
    #   return JsonResponse(serialize.data,safe=False)


#AGGREGATE


#Find the total number of books in the table — use Count('id').

        # book=Book_Models.objects.aggregate(Count_Book=Count('id'))
        # print(book)
        # return  HttpResponse(book['Count_Book']) #4
        # # return JsonResponse(book) #{'Count_Book' : 4}

#Find the total stock of all books — use Sum('stock').
        #   book=Book_Models.objects.aggregate(sums=Sum('stock'))
        #   print(book)
        #   return HttpResponse(book['sums'])

#Find the average price of all books — use Avg('price').

        #   book=Book_Models.objects.aggregate(Avrg=Avg('price'))
        #   print(book)
        #   return HttpResponse(book['Avrg'])

#Find the highest book price — use Max('price').
        #   book=Book_Models.objects.aggregate(maxi=Max('price'))
        #   print(book)
        #   return HttpResponse(book['maxi'])

#Find the lowest book price — use Min('price').
            #  book=Book_Models.objects.aggregate(mini=Min('price'))
            #  print(book)
            #  return HttpResponse(book['mini'])

#Find the total number of unique authors — use Count('author', distinct=True).
            #  book= Book_Models.objects.aggregate(uni=Count('author',distinct=True))
            #  print(book)
            #  return HttpResponse(book['uni'])
#Find the total value of all books (price × stock) — use Sum(F('price') * F('stock')).
            #  total=Book_Models.objects.aggregate(val=Sum(F('price')*F('stock')))
            #  print(total)
            #  return HttpResponse(total['val'])
#Find the total number of books published after 2020 — combine filter() with aggregate().
            #   after=Book_Models.objects.filter(published_year__gt=2021).aggregate(total=Count('published_year'))
            #   print(after)
            #   return HttpResponse(after['total'])

#Find the average stock for books priced above 500 — use filter + Avg('stock').
         
            #    total=Book_Models.objects.filter(price__gt=500).aggregate(avrg=Avg('price'))
            #    print(total)
            #    return HttpResponse (total['avrg'])

#Find the difference between max and min price using F() — use two separate aggregates and calculate in Python.
                min_price=Book_Models.objects.aggregate(F(total=(Min('price'))-(Max('price'))))
                print(min_price)
                return HttpResponse(min_price['total'])

