from django.shortcuts import render
from .models import Product
from .serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.shortcuts import get_object_or_404

def product(request):
    return render(request, "products/product.html")

@api_view(['GET']) #mohma gdn 3shan l response ysht8l w y7wl l data l json
def products(request):
    products = Product.objects.all()  #bmsk l awl l 7ga eli 3yz a3rdha
    serializer = ProductSerializer(products, many=True)  #l serializer bya5od l object y7wlo json
    return Response(serializer.data, status=200)    #lazm a-return serializer.data (y3ny arg3 python object mt7wl l json)
    
@api_view(['POST'])
def create_product(request):
    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
@api_view(['GET'])
def product_details(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    # This ONE line does the try/except/404 logic automatically for you
    #product = get_object_or_404(Product, id=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data, status= 200)

@api_view(['GET','PUT'])
def update_product(request,pk):
    if request.method == 'GET':
        product = get_object_or_404(Product, id=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=200)

    elif request.method == 'PUT':
        product = get_object_or_404(Product, id=pk)
        serializer = ProductSerializer(product, data=request.data, partial=True) #partial de m3naha lw 3delt 7ga w7da bs tmam
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)

@api_view(['GET','DELETE'])
def delete_product(request,pk):
    product = get_object_or_404(Product, id=pk)
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=200)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)







    #return render(request, "products/products.html", {'products' : Product.objects.all().filter(category = 'apple')})
    #return render(request, "products/products.html", {'products' : Product.objects.all().filter(name__exact = 'Iphone 17')})
    #return render(request, "products/products.html", {'products' : Product.objects.all().filter(name__contains = 'Ip')})
    #return render(request, "products/products.html", {'products' : Product.objects.all().filter(price__in = [30000,20000,10000])})
    #return render(request, "products/products.html", {'products' : Product.objects.all().filter(price__range = [10000,60000])})
    #return render(request, "products/products.html", 
    #{'products' : Product.objects.all().order_by('price').exclude(price = '30000'),'count' : str(Product.objects.all().count()) })
    
    #filter: bgeb kza product b3d l filter, get:btgeb 7aga w7da bs
    #kda b2olo hat kol l objects fl product class
    #return render(request, "products/products.html", {'product' : Product.objects.get(name = 'Iphone 17')})
