from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import Category, Products
from .forms import ProductForm
from django.urls import reverse_lazy

class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'category'
    template_name = 'category_list.html'

class productListView(ListView):
    queryset = Products.objects.all()
    context_object_name = 'products'
    template_name = 'product_list.html'

class ProductDetailView(DetailView):
    queryset = Products.objects.all()
    context_object_name = 'products'
    template_name = 'product_detail.html'


class ProductCreateView(CreateView):
    form_class = ProductForm
    template_name = 'product_create.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
     queryset = Products.objects.all()
     form_class = ProductForm
     context_object_name = 'product'
     template_name = 'product_update.html'
     success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    queryset = Products.objects.all()
    context_object_name = 'product'
    template_name = 'product_delete.html'










