import logging
from django.http import HttpResponse

logger = logging.getLogger('core')


def home(request):
    logger.info("Пайдаланушы басты бетке кірді")
    return HttpResponse("Django жобасы сәтті жұмыс істеп тұр!")


def error_test(request):
    try:
        result = 10 / 0
    except Exception:
        logger.error("Қате пайда болды!", exc_info=True)

    return HttpResponse("Қате лог файлына жазылды!")