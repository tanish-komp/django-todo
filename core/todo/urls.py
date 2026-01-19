from django.urls import path
from .views import get_all_todos , create_todos , delete_todos , update_todos
from django.contrib  import admin

urlpatterns = [

    path('admin/' , admin.site.urls),
    path('todos/get/' , get_all_todos),
    path('todos/create/' , create_todos),
    path('todos/update/<int:id>/' , update_todos),
    path('todos/delete/<int:id>' , delete_todos),
    
]