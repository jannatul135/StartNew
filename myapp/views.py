from django.shortcuts import render

# Create your views here.
def hello(request):
    msg = "Hello, World!"
    return render(request, 'home.html', {'message': msg})

def home(request):
    click = None
    if request.method == 'POST':  # Check if the request method is POST
        click = "Button clicked!"  # Print message to console when button is clicked
        print(click)
    else:
        click = "waiting for the button click"
    return render(request, 'home.html', {"click" : click})  # Render the home.html template