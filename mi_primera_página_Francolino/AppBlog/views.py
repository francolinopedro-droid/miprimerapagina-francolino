from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Autor, Categoria
from .forms import PostForm, AutorForm, CategoriaForm, PostSearchForm

def index(request):
    form = PostSearchForm(request.GET or None)
    posts = Post.objects.order_by('-fecha_publicacion')
    if form.is_valid():
        q = form.cleaned_data.get('q')
        if q:
            posts = posts.filter(titulo__icontains=q)
    return render(request, 'AppBlog/index.html', {'posts': posts, 'form': form})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'AppBlog/post_detail.html', {'post': post})

def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = PostForm()
    return render(request, 'AppBlog/form.html', {'form': form, 'titulo': 'Crear Post'})

def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AutorForm()
    return render(request, 'AppBlog/form.html', {'form': form, 'titulo': 'Crear Autor'})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CategoriaForm()
    return render(request, 'AppBlog/form.html', {'form': form, 'titulo': 'Crear Categoria'})
