class GraphQLContext:
    def __init__(self, request):
        self.request = request
        self.user = request.user
        self.ip = request.META.get("REMOTE_ADDR")
        self.user_get = request.get("User_Agent")
