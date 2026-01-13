from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import View,UpdateView
from task_app.models import TaskModel
from task_app.forms import TaskForm
from django.db.models import Q

from django.urls import reverse_lazy
  


# Create your views here.

class AddtaskView(View):

    def get (self,request):

        form = TaskForm() 

        return render(request,"add_task.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        form = TaskForm(request.POST)

        if form.is_valid():   

            print(form.cleaned_data) 

            task = form.save(commit=False)

            task.user = request.user

            task.save()

        # return render(request,"add_task.html",{"form":form})
        return redirect('home')

            
class TasklistView(View):

    def get(self,request):

        task = TaskModel.objects.filter(user = request.user)

        return render(request,"task_list.html",{"task": task})

# class TaskupdateView(View):

#     def get(self,request,**kwargs):

#         id = kwargs.get("pk")

#         task = TaskModel.objects.get(user=request.user,id= id)

#         form = TaskForm(instance=task)

#         return render(request,"task_update.html",{"task": task})

class TaskupdateView(UpdateView):

    model = TaskModel

    form_class = TaskForm

    template_name = "task_update.html"

    success_url = reverse_lazy("home")

    def get_queryset(self):
        
        return TaskModel.objects.filter(user = self.request.user)
    
class Taskdeleteview(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskModel,id = id,user = request.user)
    
        task.delete()

        return redirect ("home")
    
class TaskcompleteView(View):

  def get(self,request,**kwargs):
      
      id = kwargs.get("pk")

      task = get_object_or_404(TaskModel,id = id ,user = request.user)

      task.is_completed=True

      task.save()

      return redirect("home")
  
class Searchview(View):
    
    template_name = "search.html"

    def get(self,request):

        query = request.GET.get("q")

        task = TaskModel.objects.filter(user = request.user)

        if query:

            task = task.filter(Q(task_name__icontains = query) | Q(priority__icontains = query))

        return render(request,self.template_name,{"task":task})


           
          