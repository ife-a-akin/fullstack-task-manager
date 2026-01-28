from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .forms import MyForm, MyTaskForm
from .models import Task
from .serializers import TaskSerializer


@csrf_exempt
def post_task(request):
    if request.method == 'POST':
        form = MyTaskForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            description = form.cleaned_data['description']
            status = form.cleaned_data['status']
            form.save()
            return render(request, 'tasktrackerapp/success.html', {'title': title})
        else:
            return render(request, 'tasktrackerapp/form_template.html', {'title': title})
    else:
        form = MyTaskForm()
        return render(request, 'tasktrackerapp/form_template.html', {'form': form})
    
    
@csrf_exempt
def get_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    return render(request, 'tasktrackerapp/view_tasks.html', {'task': task})
    
    
@csrf_exempt
def update_task(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, id=task_id)
        return render(request, 'tasktrackerapp/update_task.html', {'task': task})
    elif request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)
        form = MyTaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_update', task_id=task.id)
    elif request.method == 'DELETE':
        task = get_object_or_404(Task, task_id)
        task.delete()

        
def delete_task(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, id=task_id)
        return render(request, 'tasktrackerapp/delete_task.html', {'task': task})
    elif request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)
        task.delete()
        return render(request, 'tasktrackerapp/success.html')



@api_view(['GET'])
def json_get_task(request, task_id):
    try:
        task = get_object_or_404(Task)
        serializer = TaskSerializer(task)   
        return Response(serializer.data)
    except Exception as e:
        print(e)
        return Response({'error': str(e)}, status=500)

@api_view(['GET'])
def getalltasks(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['GET', 'POST'])
def inputtask(request):
    if request.method == 'GET':
        return Response({"detail": "Use the form below to submit data."})
    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)



@api_view(['POST'])
def json_update_task(request):
    task_id = request.data.get('id')

    task = get_object_or_404(Task, id=task_id)
    serializer = TaskSerializer(task, request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(['POST'])
def json_delete_task(request):
    # serializer = TaskSerializer(data=request.data, partial=True)
    
    # data = request.data
    # print(data)

    # if 'id' not in request.data:
    #     return Response({"id": "Task id is required."}, status=400)
    
    # if serializer.is_valid():
    #     task_id = serializer.validated_data['id']
    #     task = get_object_or_404(Task, id=task_id)
    #     task.delete()
    #     return Response({"detail": "Task deleted"}, status=204)
    # return Response(serializer.errors, status=400)

    task_id = request.data.get('id')   # from body, since you're sending only id

    if not task_id:
        return Response({"detail": "id required"}, status=400)

    task = get_object_or_404(Task, id=task_id)
    task.delete()

    return Response({"detail": "Task deleted"}, status=204)
    

