class Service:

    def __init__(self, url):
        self._base_url = url.rstrip('/')

    @property
    def main(self):
        return f'{self._base_url}'

    @property
    def constructor(self):
        return f'{self._base_url}/'

    @property
    def feed(self):
        return f'{self._base_url}/feed'

    @property
    def account(self):
        return f'{self._base_url}/account'

    @property
    def profile(self):
        return f'{self.account}/profile'

    @property
    def login(self):
        return f'{self._base_url}/login'

    @property
    def forgot_password(self):
        return f'{self._base_url}/forgot-password'

    @property
    def register(self):
        return f'{self._base_url}/register'

    @property
    def reset_password(self):
        return f'{self._base_url}/reset-password'


stellar_burgers = Service('https://stellarburgers.nomoreparties.site')
