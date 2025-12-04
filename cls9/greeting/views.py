from django.shortcuts import render

STUDENT_RESULTS = {
    "Alice": "Passed with A grade",
    "Bob": "Passed with B grade",
    "Charlie": "Failed",
}

def student_list(request):
    students = STUDENT_RESULTS.keys()
    return render(request, "student_list.html", {"students": students})

def student_result(request, name):
    result = STUDENT_RESULTS.get(name, "Result not found")
    context = {"name": name, "result": result}
    return render(request, "student_result.html", context)
