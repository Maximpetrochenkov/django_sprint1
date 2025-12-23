from django.shortcuts import render


def about(request):
    """Страница 'О проекте'"""
    context = {
        'title': 'О проекте Blogicum',
    }
    return render(request, 'pages/about.html', context)


def rules(request):
    """Страница 'Правила'"""
    context = {
        'title': 'Правила Blogicum',
    }
    return render(request, 'pages/rules.html', context)
