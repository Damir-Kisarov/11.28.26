import json
from django.db.models import Max
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Task, SiteImage
from .forms import TaskForm


class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).order_by('status', 'due_date', '-created_at')


def list_site_images(request):
    if not request.user.is_authenticated:
        return JsonResponse({'images': []})
    images = SiteImage.objects.filter(owner=request.user).order_by('z_index', 'id')
    data = [
        {
            'id': img.pk,
            'url': img.image.url,
            'title': img.title,
            'pos_x': img.pos_x,
            'pos_y': img.pos_y,
            'rotation': img.rotation,
            'scale': img.scale,
            'z_index': img.z_index,
        }
        for img in images
    ]
    return JsonResponse({'images': data})


@require_POST
def upload_site_image(request):
    if not request.user.is_authenticated:
        return JsonResponse({'ok': False, 'error': 'Auth required'}, status=403)

    image_file = request.FILES.get('image')
    if not image_file:
        return JsonResponse({'ok': False, 'error': 'Файл не вибрано'}, status=400)

    title = request.POST.get('title', '').strip()
    try:
        pos_x = int(request.POST.get('pos_x', 120))
        pos_y = int(request.POST.get('pos_y', 120))
    except (TypeError, ValueError):
        pos_x, pos_y = 120, 120

    max_z = SiteImage.objects.filter(owner=request.user).aggregate(m=Max('z_index'))['m'] or 1

    img = SiteImage.objects.create(
        owner=request.user,
        title=title,
        image=image_file,
        pos_x=pos_x,
        pos_y=pos_y,
        rotation=0,
        scale=1.0,
        z_index=max_z + 1,
    )

    return JsonResponse({
        'ok': True,
        'id': img.pk,
        'url': img.image.url,
        'title': img.title,
        'pos_x': img.pos_x,
        'pos_y': img.pos_y,
        'rotation': img.rotation,
        'scale': img.scale,
        'z_index': img.z_index,
    })


@require_POST
def update_image_transform(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({'ok': False, 'error': 'Auth required'}, status=403)

    try:
        img = SiteImage.objects.get(pk=pk, owner=request.user)
    except SiteImage.DoesNotExist:
        return JsonResponse({'ok': False, 'error': 'Not found'}, status=404)

    try:
        data = json.loads(request.body.decode('utf-8'))
        if 'pos_x' in data:
            img.pos_x = max(0, int(round(float(data['pos_x']))))
        if 'pos_y' in data:
            img.pos_y = max(0, int(round(float(data['pos_y']))))
        if 'rotation' in data:
            img.rotation = int(round(float(data['rotation']))) % 360
        if 'scale' in data:
            img.scale = max(0.3, min(3.0, float(data['scale'])))
        if 'z_index' in data:
            img.z_index = int(data['z_index'])
        img.save(update_fields=['pos_x', 'pos_y', 'rotation', 'scale', 'z_index'])
        return JsonResponse({
            'ok': True,
            'pos_x': img.pos_x,
            'pos_y': img.pos_y,
            'rotation': img.rotation,
            'scale': img.scale,
            'z_index': img.z_index,
        })
    except Exception as e:
        return JsonResponse({'ok': False, 'error': str(e)}, status=400)


@require_POST
def delete_site_image(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({'ok': False, 'error': 'Auth required'}, status=403)
    try:
        img = SiteImage.objects.get(pk=pk, owner=request.user)
        img.delete()
        return JsonResponse({'ok': True})
    except SiteImage.DoesNotExist:
        return JsonResponse({'ok': False, 'error': 'Not found'}, status=404)


class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response