from django.shortcuts import render, redirect, get_object_or_404
from .models import Notes
from .forms import NotesForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def index(request):
    notes = Notes.objects.filter(user=request.user)   # ✅ only user notes
    return render(request, "index.html", {"notes": notes})


@login_required(login_url='login')
def new_note(request):
    form = NotesForm()
    if request.method == 'POST':
        form = NotesForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user   # ✅ link user
            note.save()
            return redirect("index")
    return render(request, "update.html", {"form": form})


@login_required(login_url='login')
def note_detail(request, pk):
    note = get_object_or_404(Notes, id=pk, user=request.user)  # ✅ secure
    form = NotesForm(instance=note)

    if request.method == 'POST':
        form = NotesForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("index")

    return render(request, "update.html", {"form": form})


@login_required(login_url='login')
def delete_note(request, pk):
    note = get_object_or_404(Notes, id=pk, user=request.user)

    if request.method == 'POST':
        note.delete()
        messages.success(request, "Note deleted successfully")
        return redirect('index')   # ✅ important

    return render(request, "delete.html", {"note": note})


@login_required(login_url='login')
def search_page(request):
    query = request.GET.get('search') or request.POST.get('search')

    notes = []
    if query:
        notes = Notes.objects.filter(
            user=request.user
        ).filter(
            heading__icontains=query
        ) | Notes.objects.filter(
            user=request.user,
            text__icontains=query
        )

        notes = notes.distinct()   # ✅ remove duplicates

    return render(request, "search.html", {"notes": notes, "query": query})