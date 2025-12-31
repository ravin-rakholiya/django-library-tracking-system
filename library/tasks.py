from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from datetime import datetime
from celery.schedules import crontab

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

@shared_task
def send_loan_overdue_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loan is OverDue',
            message=f'Hello {loan.member.user.username},\n\nYou have overdaue loaned "{book_title}".\nPlease return it as soon as possible.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

# @periodic_task(run_every=timedelta(seconds=6))
# @periodic_task(run_every=crontab(minute=1))
def check_overdue_loans():
    try:
        loans = Loan.objects.filter(is_returned = False, due_date__lte=datetime.now())
        for loan in loans:
            send_loan_overdue_notification.delay(loan.id)
    except Exception as e:
        print(e)