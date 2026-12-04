from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from .models import UserToken


class CustomTokenAuthentication(BaseAuthentication):

    def authenticate(self, request):

        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return None

        try:
            token_type, token_key = auth_header.split()
        except ValueError:
            raise AuthenticationFailed("Invalid token format.")

        if token_type.lower() != 'token':
            return None

        try:
            user_token = UserToken.objects.select_related(
                'user'
            ).get(token=token_key)

        except UserToken.DoesNotExist:
            raise AuthenticationFailed("Invalid or expired token.")

        return (user_token.user, user_token)

    def authenticate_header(self, request):
        return 'Token'