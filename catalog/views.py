from django.http import HttpRequest, HttpResponse
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DetailView,
    ListView,
    TemplateView,
)

from catalog.forms import ProductForm
from catalog.models import Product


class HomeView(ListView):
    """Контроллер главной страницы со списком товаров."""

    model = Product
    template_name = "home.html"
    context_object_name = "products"
    paginate_by = 2


class ContactsView(TemplateView):
    """Контроллер страницы контактов."""

    template_name = "contacts.html"

    def post(
        self, request: HttpRequest, *args, **kwargs
    ) -> HttpResponse:
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        print(f"\nНовое сообщение от {name} ({email}):\n{message}\n")
        context = self.get_context_data(success=True)
        return self.render_to_response(context)


class ProductDetailView(DetailView):
    """Контроллер страницы подробной информации о товаре."""

    model = Product
    template_name = "product_detail.html"
    context_object_name = "product"


class ProductCreateView(CreateView):
    """Контроллер страницы добавления нового товара."""

    model = Product
    form_class = ProductForm
    template_name = "product_create.html"

    def get_success_url(self) -> str:
        return reverse("product_detail", kwargs={"pk": self.object.pk})
