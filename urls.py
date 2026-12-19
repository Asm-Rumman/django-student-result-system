from django.urls import path

from . import views

app_name = "results"

urlpatterns = [
    path("", views.student_list, name="list"),
    path("<str:roll>/", views.result_sheet, name="sheet"),
]
