from django.shortcuts import render, get_object_or_404
from .models import *
from django.views.generic import (ListView, DetailView, CreateView, 
                                  DeleteView, UpdateView)
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


# Create your views here.

# def Home(request):
#     # post_3 = Post(title = 'Third Post', content = 'This is the third post', author = User.objects.get(id = 1))
#     first_user= User.objects.first()
#     #user_posts = first_user.posts.all()
#     # ahmed_new_post = first_user.post_set.create(title = 'newly created', content = 'newly created post')#post create l user
#     #h3mlha ISA f zorar new post

#     context = {'posts': Post.objects.all(),
#             #    'user': User.objects.all(), #8alat ab3t klmt user lw7dha context
#                }
#     #post_3.save()
#     return render(request,'blog/home.html', context)


class PostListView(ListView): #esm l class esm l model+Listview, inherits from ListView
    model = Post
    fields = '__all__'
    template_name = "blog/home.html"
    context_object_name = 'posts'
    ordering = ['-date']
    paginate_by = 3 #http://127.0.0.1:8000/blog/?page=2

class UserPostListView(ListView): #esm l class esm l model+Listview, inherits from ListView
    model = Post
    fields = '__all__'
    template_name = "blog/user_posts.html"
    context_object_name = 'posts'
    paginate_by = 3

    def get_queryset(self):
        user = get_object_or_404(User, username = self.kwargs.get('username'))#kwargs: query parameters dictionary
        return Post.objects.filter(author = user).order_by('-date')
      #shbh l waiter eli masek note l note de hya l kwargs, wl waiter hwa l self, by get l username mn l url

class PostDetailView(DetailView):
    model = Post
    #hwa automatic mstny template esmo post_detail gwa blog app(modelname_viewtype.html)
    #w mstny lw mktbtsh context object name ykon l context name klmt object

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'content'] #l default template = 'modelname_form, l fields egbary 
    #wl context name bta3 l form = {{form}}
    success_url = reverse_lazy('blog:Home')
    # reverse_lazy() waits until the URL is actually needed

    def form_valid(self, form):
        form.instance.author = self.request.user #k2ni b2ol bzbt:
       #form.post.author = post.user 
        return super().form_valid(form) #b2olo sh8l function 3l parent class dh m3na super() w bsh8l l function fl 
       #return tany 3shan y2ra satr l author definition

class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView): #l update msh m7tag template m5sos
    model = Post
    fields = ['title','content']

    def form_valid(self,form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def test_func(self):#de 3shan at2kd en mfesh 7d tany b3dl post l original user(l author), 
        #btsht8l 3la l userpassesmixin, hwa l class dh byt3rf 3la l test_func
        post = self.get_object() #l object hna hwa l instance from the model
        if self.request.user == post.author: #lw l logged in user hwa l object.author
            return True
        return False

class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):#original template: post_confirm_delete
    model = Post
    success_url = reverse_lazy('blog:Home')

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False
    
