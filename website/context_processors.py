from django.conf import settings
import os

def company_settings(request):
    return {
        "company_name": os.getenv("COMPANY_NAME", "RivTrans Express"),
        "company_email": os.getenv("COMPANY_EMAIL", ""),
        "company_phone": os.getenv("COMPANY_PHONE", ""),
        "company_address": os.getenv("COMPANY_ADDRESS", ""),
    }
