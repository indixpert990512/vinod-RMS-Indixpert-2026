import uuid
class Rejister:
    def signup_user(self):
        user_id=str(uuid.uuid4())
        

        user_id_input=input("please enter your id: ").strip()
        if not user_id_input.isdigit():
            print("please enter your digit")
            return
        user_id_input=int(user_id_input)
        
        name=input("please enter your name: ").strip()
        
        if not name.replace(" ","").isalpha():
            print("please enter only latter")
            return

        email=input("please enter your email: ").strip()

        if "@" not in email or "." not in email:
            print("invalid email format")
            return 
            print("singnup successful ")

ob=Rejister()
ob.signup_user()