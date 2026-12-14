import random
from django.shortcuts import render


def generate_task(mode):
    if mode == 'equations':
        eq_type = random.choice(['x_plus', 'plus_x', 'x_minus', 'minus_x'])
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        total = a + b

        if eq_type == 'x_plus':
            return f"x + {a} = {total}", b
        elif eq_type == 'plus_x':
            return f"{a} + x = {total}", b
        elif eq_type == 'x_minus':
            return f"x - {a} = {b}", total
        else:
            return f"{total} - x = {a}", b
    else:
        op = random.choice(['+', '-'])
        if op == '+':
            a = random.randint(1, 15)
            b = random.randint(1, 20 - a)
            return f"{a} + {b} = ?", a + b
        else:
            a = random.randint(2, 20)
            b = random.randint(1, a)
            return f"{a} - {b} = ?", a - b


def index(request):
    mode = request.GET.get('mode', 'expressions')
    message = None
    is_correct = None

    if 'score' not in request.session:
        request.session['score'] = 0

    if request.method == 'POST':
        user_answer = request.POST.get('answer')
        correct_answer = request.session.get('correct_answer')
        task_text = request.session.get('task_text')
        mode = request.POST.get('mode', 'expressions')

        if user_answer is not None and user_answer.isdigit():
            if int(user_answer) == correct_answer:
                solved_text = task_text.replace('?', str(correct_answer)).replace('x', str(correct_answer))
                message = f"Молодец! Правильно: {solved_text}"
                is_correct = True
                request.session['score'] += 1
                task_text, correct_answer = generate_task(mode)
                request.session['task_text'] = task_text
                request.session['correct_answer'] = correct_answer
            else:
                message = "Попробуй ещё раз! Посчитай внимательнее."
                is_correct = False
        else:
            message = "Пожалуйста, введи число."
            is_correct = False
    else:
        task_text, correct_answer = generate_task(mode)
        request.session['task_text'] = task_text
        request.session['correct_answer'] = correct_answer

    context = {
        'task': request.session.get('task_text'),
        'mode': mode,
        'message': message,
        'is_correct': is_correct,
        'score': request.session.get('score', 0),
    }
    return render(request, 'trainer/index.html', context)