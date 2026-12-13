from django.urls import include,path

from . import views

app_name = 'polls'
urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('<int:pk>/', views.DetailView.as_view(), name='detail'),
    path('<int:pk>/results/', views.ResultsView.as_view(), name='results'),
    path('<int:question_id>/vote/', views.vote, name='vote'),
    path('notes/', views.NotesView.as_view(), name='notes'),
    path('notes/add/', views.note, name='add_note'),
    path('notes/<int:pk>/', views.NoteDetailView.as_view(), name='note_detail'),
    path('search/', views.search, name='search'),
    path('logout/', views.logout_view, name='logout_view'),
]
