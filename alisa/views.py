from django.http import JsonResponse

def alisa_chat(request):
    msg = request.GET.get('msg','')
    response = f"ALISA siap membantu: {msg}"
    return JsonResponse({'response': response})
