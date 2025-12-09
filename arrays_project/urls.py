from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('arrays_app.urls')),
]

admin.site.site_header = "Адміністративна панель - Авто майстерня Ford"
admin.site.site_title = "Адмін панель"
admin.site.index_title = "Управління базою даних авто майстерні"

