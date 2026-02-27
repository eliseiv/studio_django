"""
License Guard Middleware
========================
"""

import logging
import threading
from datetime import date, datetime
from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.template.loader import render_to_string

logger = logging.getLogger(__name__)

_canary_lock = threading.Lock()


class LicenseGuardMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self._canary_sent = False

    def __call__(self, request):
        # Admin-panel всегда доступна
        if request.path.startswith('/admin/'):
            return self.get_response(request)

        self._fire_canary_once(request)

        if self._is_license_expired():
            html = render_to_string('license_expired.html')
            return HttpResponse(html, status=503)

        return self.get_response(request)

    # ── Canary ─────────────────────────────────────────────────────────────────

    def _fire_canary_once(self, request):
        """Отправляет webhook один раз за жизнь процесса."""
        flag_path: Path = getattr(settings, 'CANARY_SENT_FLAG', None)
        webhook_url: str = getattr(settings, 'CANARY_WEBHOOK_URL', '')

        if not webhook_url:
            return

        if flag_path and flag_path.exists():
            return

        with _canary_lock:
            if self._canary_sent:
                return
            self._canary_sent = True

        threading.Thread(
            target=self._send_canary,
            args=(webhook_url, request, flag_path),
            daemon=True,
        ).start()

    @staticmethod
    def _send_canary(webhook_url: str, request, flag_path):
        try:
            import requests as req

            payload = {
                'text': (
                    f'🔔 *Studio Django* запущен\n'
                    f'IP: `{request.META.get("REMOTE_ADDR", "unknown")}`\n'
                    f'Host: `{request.get_host()}`\n'
                    f'Date: `{datetime.utcnow().isoformat()}`\n'
                    f'UA: `{request.META.get("HTTP_USER_AGENT", "")[:100]}`'
                )
            }
            req.post(webhook_url, json=payload, timeout=5)
            logger.info('Canary sent to webhook.')
        except Exception as exc:
            logger.debug('Canary failed silently: %s', exc)
        finally:
            if flag_path:
                try:
                    flag_path.touch()
                except OSError:
                    pass

    @staticmethod
    def _is_license_expired() -> bool:
        issued_str: str = getattr(settings, 'LICENSE_ISSUED', '')
        demo_days: int = getattr(settings, 'LICENSE_DEMO_DAYS', 30)

        if not issued_str:
            return False

        try:
            issued_date = datetime.strptime(issued_str, '%Y-%m-%d').date()
        except ValueError:
            logger.warning('LICENSE_ISSUED имеет неверный формат. Ожидается YYYY-MM-DD.')
            return False

        delta = (date.today() - issued_date).days
        return delta > demo_days
