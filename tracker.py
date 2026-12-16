inquiries =[]  

while True: 
    print ("=== Inquiry tracker ===")
    print ("1) Add Inquiry ")
    print ("2) View All ")
    print ("3) Search ")
    print ("4) Marked follow up ")
    print ("5) Quit")

    choice= input("Choose an option: ") 
    print ("You chose", choice)
    if choice == "1":
        name = input("Customer name: ")
        destination = input("Destination: ")
        phone = input("Phone: ")
        budget = input("Budget: ")
        inquiry ={
            "name": name,
            "destination": destination,
            "phone": phone,
            "budget": budget,
            "status": "new"
        }
        inquiries.append(inquiry)
        print("Saved! Total inquiries", len(inquiries))  
    elif choice == "2":
        if len(inquiries) == 0:
            print("No inquiries yet.")
        else:
            for item in inquiries: 
                print(item['name'], "|", item['destination'], "|", item["phone"], "|", item["budget"], "|", item["status"])  
    elif choice == "3":
        print("Search - coming soon")
    elif choice == "4":
        print("Mark follwed up - coming soon")
    elif choice == "5":
        print("Good bye") 
        break
    else:
        print("Invalid choice, try again")








    