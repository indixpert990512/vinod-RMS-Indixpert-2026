class Restaurant:
      def staff_list_menu(self):
          while True:
           print(" *******Staff Menu*******\n ")
           print("1. Book Table & Take Order ")
           print("2. Advance Table Booking ")
           print("3. Packed Order ")
           print("4. Exit")

           self.user_input()
      def user_input(self):
          try:
                option=int(input("please enter option "))
                if   option==1:
                     self.book_table()
                elif option==2:
                     self.advance_booking()
                elif option==3:
                     self.Packed_order()
                elif option==4:
                     print("Exiting...Thank you ")
                     
                     Exit()
                else:
                     print("Invalid option ")
          except ValueError:
                     print("lease enter avalid number! ")
      def book_table(self):
          name=input("enter customer name: ")
          table_no=input("enter table number ")
          print(f"Table{table_no}booked for {name}")

      def advance_booking(self):
          name=input("enter customer name")
          date=input("enter booking date: ")
          print(f"Advance booking done for {name} on {date}")
      def Packed_order(self):
          name=input("enter customer name: ")
          item=input("enter food item: ")
          print(f"Packed order'{item}'ready for{name}")

     obj = Restaurant()
     obj.staff_list_menu()