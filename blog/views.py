from django.shortcuts import render
from django.views.generic import ListView,DetailView
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from .models import Post
# Create your views here.


class PostListView(ListView):
    model = Post
    template_name = 'home.html'



class PostDetailView(DetailView):
    model=Post
    template_name = 'detail.html'



class BlogCreateView(CreateView):
    model = Post
    template_name = 'post_new.html'
    fields = ['title','author','body']



class BlogUpdateView(UpdateView):
    model=Post
    template_name = 'post_edit.html'
    fields = ['title','body']



class BlogDeleteView(DeleteView):
    model = Post
    template_name = 'delete.html'
    success_url = reverse_lazy('home')


class Salom(UpdateView):
    model = Post
    template_name = 'salom.html'
