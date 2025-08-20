from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')

def members(request):
    return render(request, 'members.html', context={})

def member(request, id):
    id = int(id)
    name_list = ['Taro', 'Jiro', 'Hanako', 'Yoshiko']
    image_path_list = ['taro.jpg', 'jiro.jpg','hanako.jpg','yoshiko.jpg']
    join_day_list = ['yyyy/mm/dd', 'yyyy/mm/dd', 'yyyy/mm/dd', 'yyyy/mm/dd']
    duration_list = ['x年yヵ月', 'x年yヵ月', 'x年yヵ月', 'x年yヵ月']

    return render(request, 'member.html', context={
        'name':name_list[id],
        'image_path':image_path_list[id],
        'join_day':join_day_list[id],
        'duration':duration_list[id],
        'id':f'{id}'
    })