class Admin:
    def Admin_menu(self):
        while True:
             print("\n*******Admin Menu*******")
             print("1. Add dish ")
             print("2. Add new category ")
             print("3. Add staff ")
             print("4. Updatw dish price ")
             print("5. Remove staff ")
             print("6. Delete category ")
             print("7. Delete dish ")
             print("8. Show staff ")
             print("9. Price and discount management ")
             print("10. Log out ")
         
             self.user_input()
    def user_input(self):
        try:
             option=int(input("please enter option "))
             if option==1:
                print("Add dish selected: ")
             elif option==2:
                print("Add New category selected: ")
             elif option==3:
                print("Add staff selected: ")
             elif option==4:
                print("Update price selected: ")
             elif option==5:
                print("Remove staff selected: ")
             elif option==6:
                print("Delete category selected: ")
             elif option==7:
                print("Delete dish selected: ")
             elif option==8:
                print("Show staff selected: ")
             elif option==9:
                print("Price & discount management: ")
             elif option==10:
                print("Loging out...")
                 break
             else:
                print("invalid option: ")
        except ValueError:
            print("enter valid number: ")


obj=Admin()
obj.Admin_menu()