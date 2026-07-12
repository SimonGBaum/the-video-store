from classes.customer_types import Customer_px, Customer_pf, Customer_sx, Customer_sf, Customer, Video
import csv


class Store:

    def __init__(self, name:str,
                 ):
        self.name = name
        self.menu = menu
        self.customer_types = {'px': Customer_px, 'pf': Customer_pf, 'sx': Customer_sx, 'sf': Customer_sf,}
        self.customers = {1: Customer(1, 'sx', 'Monica', 'Gellar', []),}
        self.inventory = {'WALL-E': Video('WALL-E', 'G', 2008, 2),}
   
    

# ## Instance Methods for Store Class
# # New Customer Method
#     def new_customer(self)->None:
#         pass

# # Load Data Method
#     def load_data(self)->dict:
#         pass

# # View Inventory Method
#     def view_inventory(self)->None:
#         pass

# # View Customers Method
#     def view_customers(self)->None:
#         pass

# # Get Customer By Id Method
#     def get_customer_by_id(self)->Customer:
#         pass

# # Get Video By Title Method
#     def get_video_by_title(self)->Video:
#         pass

# # Rent Video Method
#     def rent_video(self)->None:
#         pass

# # Return Video Method
#     def return_video(self)->None:
#         pass

# # Run Store Method
#     def run_store(self)->str:
#         pass
    


# ## Video Inventory Menu Method
def menu(self, mode):
    while True:
        mode = input("\nWelcome to Code Platoon Video!\nPlease select an option:\n1. View Inventory\n2. View Customers\n3. New Customer\n4. Rent a Video\n5. Return a Video\n6. Exit\n")
        
#         if mode == "1":
#             pass
#         elif mode == "2":
#             pass
#         elif mode == "3":
#             pass
#         elif mode == "4":
#             pass
#         elif mode == "5":
#             pass
#         elif mode == "6":
#             break