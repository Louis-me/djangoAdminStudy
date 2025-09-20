
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import Http404

from django.urls import reverse_lazy
from django.utils.timezone import now
from django.views.generic import TemplateView, CreateView, ListView, DetailView, UpdateView, DeleteView

from TestModel.forms.book import BookForm
from TestModel.models import Book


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