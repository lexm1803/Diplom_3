


class UrlBuilder:

    def __init__(self):
        self._base_url = 'https://stellarburgers.education-services.ru'
        self._forgot_page = '/forgot-password'
        self._login_page = '/login'
        self._order_feed = '/feed'
        self._profile_page = '/account/profile'

    @property
    def main_page(self):
        return f'{self._base_url}'

    @property
    def forgot_page(self):
        return f'{self._base_url}{self._forgot_page}'
        
    @property
    def login_page(self):
        return f'{self._base_url}{self._login_page}'

    @property
    def order_page(self):
        return f'{self._base_url}{self._order_feed}'
    
    @property
    def profile_page(self):
        return f'{self._base_url}{self._profile_page}'
    
    @property
    def endpoint_url(self):
        urls = {
        "api_register_url": f'{self._base_url}/api/auth/register',
        "api_delete_url": f'{self._base_url}/api/auth/user'
        }
        return urls