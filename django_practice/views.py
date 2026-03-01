from django.http import HttpResponse
from friends.models import Friend
from django.template.loader import render_to_string
import random
def home_view(request):
    id = random.randint(1, 4)
    friend_data = Friend.objects.get(id= id)
    my_list = Friend.objects.all()
    context = {
        'name': friend_data.name,
        'occupation': friend_data.occupation,
        'posting': friend_data.posting,
        'number': friend_data.number,
        'my_list': my_list
    }
    html_data = render_to_string("home_view.html",context=context)
    return HttpResponse(html_data)