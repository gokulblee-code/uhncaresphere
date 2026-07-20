from django.utils.cache import patch_cache_control

class DisableBackButtonMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        print("🚀 DisableBackButtonMiddleware applied")  # Debug
        patch_cache_control(response, no_cache=True, no_store=True, must_revalidate=True)
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        return response
