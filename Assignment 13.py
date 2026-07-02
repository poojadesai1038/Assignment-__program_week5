class College:
    college_name = "KHC College"

    @classmethod
    def change_college_name(cls, new_name):
        cls.college_name = new_name


print("Before change:", College.college_name)

College.change_college_name("Kolhapur College")

print("After change:", College.college_name)