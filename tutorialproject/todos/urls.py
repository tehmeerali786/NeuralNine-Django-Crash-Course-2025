from django.urls import path 

from . import views 

urlpatterns = [
    path('hello', views.hello_world_view, name='hello_world'),
    path('', views.hello_python_view, name='hello_programming'),
    path('htmlrender', views.hello_html_view, name='hello_html'),
    path('helloname/<str:name>', views.hello_path, name='hello_path'),
    path('helloadd/<int:num1>/<int:num2>', views.hello_add, name='hello_add'),
    path('helloquerry', views.hello_querry, name='hello_querry'),
    path('special', views.special_view, name='special_view'),
    path('postendpoint', views.post_example, name='post_example'),
    path('submitexample', views.submit_example, name='submit_example'),
    path('submitdjango', views.submit_django_form, name='submit_django'),
    path('templating', views.template_view, name='template_view'),
    path('todos', views.todos_view, name='todos'),
    path('person/<int:person_id>', views.person_details, name='person_details'),
    path('delete_todo/<int:todo_id>', views.delete_todo, name='delete_todo'),
    path('toggle_todo/<int:todo_id>', views.toggle_todo_done, name='toggle_todo'),
    
]