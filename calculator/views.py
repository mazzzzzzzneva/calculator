from django.shortcuts import render, redirect
from .models import CalcHistory

def home(request):
    result = None
    history = CalcHistory.objects.all().order_by('-date')
    
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1'))
            num2 = float(request.POST.get('num2'))
            op = request.POST.get('operation')
            
            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    result = 'Ошибка: деление на ноль!'
                else:
                    result = num1 / num2
            
            if result != 'Ошибка: деление на ноль!':
                CalcHistory.objects.create(
                    a=num1, b=num2, operation=op, result=result
                )
        except:
            result = 'Ошибка ввода!'
    
    return render(request, 'calculator/calc.html', {
        'result': result, 
        'history': history
    })

def delete_history(request):
    CalcHistory.objects.all().delete()
    return redirect('home')