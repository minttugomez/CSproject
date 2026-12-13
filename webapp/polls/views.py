import logging

from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic

from .models import Choice, Note, Question

logger = logging.getLogger(__name__)

class IndexView(LoginRequiredMixin, generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by('-pub_date')[:5]

class DetailView(LoginRequiredMixin, generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'

class ResultsView(LoginRequiredMixin, generic.DetailView):
    model = Question
    template_name = 'polls/results.html'

@login_required
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "You didn't select a choice.",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))

class NotesView(LoginRequiredMixin, generic.ListView):
    model = Note
    template_name = 'polls/notes.html'

    def get_queryset(self):
        """Return all user's notes"""
        return Note.objects.filter(user=self.request.user)

@login_required
def note(request):
    note = Note(user=request.user, title=request.POST['title'], text_field=request.POST['text_field'])
    note.save()
    return HttpResponseRedirect(reverse('polls:notes'))

class NoteDetailView(LoginRequiredMixin, generic.DetailView):
    model = Note
    template_name = 'polls/note_detail.html'
    def get_queryset(self):
        """Return all user's notes"""

        return Note.objects.all() # Flaw 1

        # Flaw 1 fix:
        # return Note.objects.filter(user=self.request.user)

@login_required
def search(request):
    query = request.GET.get('query', '')

    results = Question.objects.raw(f"SELECT * FROM polls_question WHERE question_text LIKE '%{query}%' ") # Flaw 3

    # Flaw 3 fix:
    # results = Question.objects.filter(question_text__icontains=query)

    return render(request, 'polls/search.html', {
            'query': query,
            'results': results
        })

def logout_view(request):

    return HttpResponseRedirect(reverse('login')) # Flaw 4 (missing logout(request))

    # Flaw 4 fix:
    # logout(request)
    # return HttpResponseRedirect(reverse('login'))

# Flaw 5: Failed logins not logged

# Flaw 5 fix:
# @receiver(user_login_failed)
# def log_failed_login(sender, credentials, request, **kwargs):
    # username = credentials.get('username')
    # ip = request.META.get('REMOTE_ADDR')
    # logger.warning(f'Failed login for {username} at {ip}')
