
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import Http404

from django.urls import reverse_lazy
from django.utils.timezone import now
from django.views.generic import TemplateView, CreateView, ListView, DetailView, UpdateView, DeleteView

from TestModel.forms.book import BookForm
from TestModel.forms.forms import AuthorForm, AuthorDetailForm
from TestModel.forms.publish import PublishForm
from TestModel.models import Book, Publish, Author


class BookAdd(LoginRequiredMixin, CreateView):
    model = Book
    # fields = ['title', 'price']
    form_class = BookForm

    template_name = 'add.html'
    success_url = reverse_lazy('book_list')
    # 默认实现了 form_valid()  简单重定向至 success_url
    def form_valid(self, form):
        book = form.save(commit=False)
        book.pub_date = now().strftime("%Y-%m-%d")
        book.save()
        return super().form_valid(form)
class BookDetail(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'detail.html'

    def get_object(self, queryset=None):
        try:
            obj = Book.objects.get(pk=self.kwargs['pk'])
        except Book.DoesNotExist:
            raise Http404("Book does not exist")
        return obj
class BookDelete(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """
    权限控制：UserPassesTestMixin 允许你在视图级别进行自定义权限检查。
    """
    model = Book
    template_name = 'delete.html'
    success_url = reverse_lazy('book_list')
    #     test_func: 这是 UserPassesTestMixin 要求实现的方法，用于定义具体的权限检查逻辑。如果 test_func 返回 True，则允许用户访问视图；否则，返回 False 并抛出 PermissionDenied 异常。
    def test_func(self):
        book = self.get_object()
        # 确保只有书籍的所有者或管理员才能删除书籍
        return self.request.user.is_superuser or self.request.user == book.owner

    def get_object(self, queryset=None):
        try:
            obj = Book.objects.get(pk=self.kwargs['pk'])
        except Book.DoesNotExist:
            raise Http404("Book does not exist")
        return obj

class BookEdit(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm

    template_name = 'edit.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        book = form.save(commit=False)
        book.pub_date = now().strftime("%Y-%m-%d")
        book.save()
        return super().form_valid(form)
class BookList(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'index.html'
    context_object_name = 'latest_book_list'
    paginate_by = 5

    def get_queryset(self):
        title = self.request.GET.get("title", "")
        if title:
            return Book.objects.filter(title__contains=title).order_by("-pub_date")
        else:
            return Book.objects.order_by("-pub_date")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_term'] = self.request.GET.get("title", "")
        return context


class PublishList(LoginRequiredMixin, ListView):
    model = Publish
    template_name = 'publish_index.html'
    context_object_name = 'latest_publish_list'
    paginate_by = 5

    def get_queryset(self):
        name = self.request.GET.get("name", "")
        if name:
            return Publish.objects.filter(name__contains=name).order_by("-id")
        else:
            return Publish.objects.order_by("-id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_term'] = self.request.GET.get("name", "")
        return context


class PublishAdd(LoginRequiredMixin, CreateView):
    model = Publish
    form_class = PublishForm

    template_name = 'publish_add1.html'
    success_url = reverse_lazy('publish_list')
    # 默认实现了 form_valid()  简单重定向至 success_url
    def form_valid(self, form):
        book = form.save(commit=False)
        book.save()
        return super().form_valid(form)
# Author Views
class AuthorList(LoginRequiredMixin, ListView):
    model = Author
    template_name = 'author_list.html'
    context_object_name = 'authors'


class AuthorCreate(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'author_form.html'
    success_url = reverse_lazy('author_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.method == 'POST':
            context['detail_form'] = AuthorDetailForm(self.request.POST)
        else:
            context['detail_form'] = AuthorDetailForm()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        detail_form = context['detail_form']
        if detail_form.is_valid():
            author_detail = detail_form.save(commit=False)
            author_detail.save()  # 先保存个人明细页面
            author = form.save(commit=False)
            author.au_detail = author_detail
            author.save() # 再保存个人信息
            return super().form_valid(form)
        else:
            return self.render_to_response(context)

class AuthorDetail(LoginRequiredMixin, DetailView):
    model = Author
    template_name = 'author_detail.html'
    context_object_name = 'author'

class AuthorUpdate(LoginRequiredMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = 'author_form.html'
    success_url = reverse_lazy('author_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.method == 'POST':
            context['detail_form'] = AuthorDetailForm(self.request.POST, instance=self.object.au_detail)
        else:
            context['detail_form'] = AuthorDetailForm(instance=self.object.au_detail)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        detail_form = context['detail_form']
        if detail_form.is_valid():
            author_detail = detail_form.save(commit=False)
            author_detail.save()  # Save AuthorDetail first to update it
            author = form.save(commit=False)
            author.au_detail = author_detail
            author.save()
            return super().form_valid(form)
        else:
            return self.render_to_response(context)

class AuthorDelete(LoginRequiredMixin, DeleteView):
    model = Author
    template_name = 'author_confirm_delete.html'
    success_url = reverse_lazy('author_list')
