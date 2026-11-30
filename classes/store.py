from classes.customer_types import Customer_px, Customer_pf, Customer_sx, Customer_sf, Customer, Video
import csv


class Store:

    def __init__(self, name:str,
                 customers_path="./data/customers.csv",
                 videos_path="./data/videos.csv",
                 ):
        self.name = name
        self.customers_path = customers_path
        self.videos_path = videos_path
        self.customer_types = {'px': Customer_px, 'pf': Customer_pf, 'sx': Customer_sx, 'sf': Customer_sf,}
        self.customers = self.load_data(customers_path, "customer")
        self.inventory = self.load_data(videos_path, "video")
        self.menu = "\nWelcome to Code Platoon Video!\nPlease select an option:\n1. View Inventory\n2. View Customers\n3. New Customer\n4. Rent a Video\n5. Return a Video\n6. Exit\n"
   
    

# ## Instance Methods for Store Class
# # New Customer Method
    def new_customer(self)->'Customer':
        first_name = input("What is the first name of this customer?\n")
        last_name = input("What is the last name of this customer?\n")
        account_type = input("what is the account type? (sx/px/sf/pf)\n")
        while account_type not in self.customer_types:
            account_type = input("Invalid account type. Please enter sx, px, sf or pf:\n")
        
        new_id = Customer.generate_id()
        customer_class = self.customer_types[account_type]
        new_customer = customer_class(new_id, account_type, first_name, last_name, [])
        
        self.customers[new_id] = new_customer
        return new_customer

# # Load Data Method
    def load_data(self, path, type)->dict:
        data = {}
        with open(path, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if type == "video":
                    video = Video.create_video(row)
                    data[video.title] = video
                elif type == "customer":
                    customer_class = self.customer_types[row["account_type"]]
                    customer = customer_class.create_customer(row)
                    data[customer.id] = customer
        return data

# # Save Data Method
    def save_data(self)->None:
        with open(self.customers_path, "w", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["id", "account_type", "first_name", "last_name", "current_video_rentals"])
            for c in self.customers.values():
                writer.writerow([c.id, c.account_type, c.first_name, c.last_name, "/".join(c.current_video_rentals)])
        with open(self.videos_path, "w", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["title", "rating", "release_year", "copies_available"])
            for v in self.inventory.values():
                writer.writerow([v.title, v.rating, v.release_year, v.copies_available])

# # View Inventory Method
    def view_inventory(self)->None:
        for video in self.inventory.values():
            print(video)

# # View Customers Method
    def view_customers(self)->None:
        for customer in self.customers.values():
            print(customer)

# # Get Customer By Id Method
    def get_customer_by_id(self)->Customer:
        customer_id = input("What is the customer's id?\n")
        return self.customers.get(int(customer_id)) if customer_id.isdigit() else None

# # Get Video By Title Method
    def get_video_by_title(self)->Video:
        title = input("What is the title of the video?\n")
        return self.inventory.get(title.title())

# # Rent Video Method
    def rent_video(self)->None:
        customer = self.get_customer_by_id()
        video = self.get_video_by_title()
        if customer is None or video is None:
            print("Customer or video not found.")
            return
        if video.copies_available > 0 and customer.can_rent(video):
            customer.add_rental(video)
            print(f"Success! {customer.first_name} rented {video.title}.")
        else:
            print(f"{customer.first_name} cannot rent {video.title} right now.")

# # Return Video Method
    def return_video(self)->None:
        customer = self.get_customer_by_id()
        video = self.get_video_by_title()
        if customer is None or video is None:
            print("Customer or video not found.")
            return
        if video.title not in customer.current_video_rentals:
            print(f"{customer.first_name} does not have {video.title} rented.")
            return
        customer.return_rental(video)
        print(f"Success! {customer.first_name} returned {video.title}.")

# # Run Store Method
    def run_store(self)->str:
        while True:
            mode = input(self.menu)
            if mode == "1":
                self.view_inventory()
            elif mode == "2":
                self.view_customers()
            elif mode == "3":
                self.new_customer()
            elif mode == "4":
                self.rent_video()
            elif mode == "5":
                self.return_video()
            elif mode == "6":
                return f"Thank you for visiting {self.name}! Goodbye!"
            else:
                print("Invalid option. Please try again.")