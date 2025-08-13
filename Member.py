# do member class

class Member:
    def __init__(self, mem_id, mem_name, mem_email, mem_class, class_points, stocks=0):
        self.mem_id = mem_id
        self.mem_name = mem_name
        self.mem_email = mem_email
        self.mem_class = mem_class
        self.class_points = class_points
        self.stocks = stocks

    def __str__(self):
        return f"{self.mem_id}\t{self.mem_name}\t{self.mem_email}\t{self.mem_class}\t{self.class_points}\t{self.stocks}"