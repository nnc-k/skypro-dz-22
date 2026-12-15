from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "home.html")


def contacts(request: HttpRequest) -> HttpResponse:
    # Если пришел POST-запрос (форма отправлена)
    if request.method == "POST":
        # Получаем данные из формы
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Выводим данные в консоль (чтобы убедиться, что всё работает)
        print(f"\nНовое сообщение от {name} ({email}):\n{message}\n")

        # Рендерим страницу заново, но с флагом success=True
        return render(request, "contacts.html", {"success": True})

    # Если пришел GET-запрос (просто открыли страницу)
    return render(request, "contacts.html")
