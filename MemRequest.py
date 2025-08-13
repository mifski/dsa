class MemRequest:
    def __init__(self, member_id, request):
        self.member_id = member_id
        self.request = request

    def __str__(self):
        return f"Member ID: {self.member_id}, Request: {self.request}"
