from django.shortcuts import redirect

def author_required(view_func):

    def wrapper(request,*args,**kwargs):

        if request.user.role != "Author":
            return redirect("post_list")

        return view_func(request,*args,**kwargs)

    return wrapper