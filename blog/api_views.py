from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Post
from .serializers import PostSerializer
from django.shortcuts import get_object_or_404

# @api_view(['GET','POST'])
# def post_list(request):
#     if request.method == 'GET':
#         posts = Post.objects.all()
#         serializer = PostSerializer(posts, many=True)
#         return Response(serializer.data)

#     elif request.method == 'POST':
#         serializer = PostSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status= 201)
#         return Response(serializer.errors, status= 400)

class PostList(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer


@api_view(['GET', 'PUT', 'DELETE'])
def post_detail(request,pk):
    post = get_object_or_404(Post, id=pk)

    if request.method == 'GET':
        serializer = PostSerializer(post)
        return Response(serializer.data, status= 200)
    
    elif request.method == 'PUT':
        serializer = PostSerializer(post, data=request.data, partial= True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= 200)
        return Response(serializer.errors, status= 400)
        
    elif request.method == 'DELETE':
        post.delete()
        return Response(status= status.HTTP_204_NO_CONTENT)