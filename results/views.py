from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student, Result
from django.http import HttpResponse
from reportlab.pdfgen import canvas

# Create your views here.

@login_required
def dashboard(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return redirect('login')  

    results = Result.objects.filter(student=student)

    total_obtained = sum(r.obtained_marks for r in results)
    total_marks = sum(r.subject.total_marks for r in results)

    if total_marks > 0:
        percentage = (total_obtained / total_marks) * 100
        percentage = round(percentage, 2) 
    else:
        percentage = 0

    context = {
        'student': student,
        'results': results,
        'total_obtained': total_obtained,
        'total_marks': total_marks,
        'percentage': percentage,
    }

    return render(request, 'results/dashboard.html', context)


@login_required
def report_card_pdf(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return redirect('login')
    
    results = Result.objects.filter(student=student)

    response = HttpResponse(content_type='application/pdf')  
    response['Content-Disposition'] = f'attachment; filename="{student.user.username}_report.pdf"'   
    pdf = canvas.Canvas(response) 
    pdf.setTitle("Report Card")   
    y = 800  

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(200, y, "Student Report Card")
    y -= 40    
    
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"Name: {student.user.username}")
    y -= 20
    pdf.drawString(50, y, f"Roll Number: {student.roll_number}")
    y -= 20
    pdf.drawString(50, y, f"Class: {student.class_name}")
    y -= 30

    pdf.drawString(50, y, "Subject")
    pdf.drawString(200, y, "Marks Obtained")
    pdf.drawString(350, y, "Total Marks")
    pdf.drawString(450, y, "Grade")
    y -= 20

    total_obtained = 0
    total_marks = 0

    for r in results:
        pdf.drawString(50, y, r.subject.name)
        pdf.drawString(200, y, str(r.obtained_marks))
        pdf.drawString(350, y, str(r.subject.total_marks))
        pdf.drawString(450, y, r.calculate_grade())
        y -= 20

        total_obtained += r.obtained_marks
        total_marks += r.subject.total_marks

    y -= 10
    percantage = (total_obtained / total_marks) * 100 if total_marks > 0 else 0
    percantage = round(percantage, 2)

    pdf.drawString(50, y, f"Total Marks Obtained: {total_obtained} / {total_marks}")
    y -= 20
    pdf.drawString(50, y, f"Percantage: {percantage}%")

    pdf.showPage()
    pdf.save()
    return response

    



