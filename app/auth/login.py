from app.auth.login_user.signup_user import Authentication
from app.auth.login_user.signup_user import password
from app.auth.login_user.signup_user import Exit
class Authentication:
    def login_user(self):
        while True:
             print("1. login ")
             print("2. password ")
             print("3. Exit ")
             self.user_input()
        
    def user_input(self):

        option=int(user_input("please enter any option: "))
        if  option==1:
            login()
        elif option==2:
            password()
        elif option==3:
            Exit()
        else:
            print("invalid option")

ob = Authentication()
ob.login_user()
ob.user_input()
