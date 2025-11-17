from celery import shared_task
from django.core.mail import send_mail, get_connection
import ssl

@shared_task
def send_created_product_email(product_title):
    try:
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        connection = get_connection()
        connection.ssl_context = ssl_context
        
        send_mail(
            subject='New Created the Product',
            message=f'New Added The Product: {product_title}',
            from_email="eldar6251@gmail.com",
            recipient_list=["liyev8024@gmail.com"],
            fail_silently=False,
            connection=connection,
        )
    except Exception as e:
        print(f"Email göndərmə uğursuz oldu: {str(e)}")
        raise e