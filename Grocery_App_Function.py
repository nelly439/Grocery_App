def add_items_to_the_list(Grocery_list, new_Grocery):
	new_Grocery.append(Grocery_list)

def Add_Grocery(new_Grocery, Grocery_list = []):
	new_Grocery = input("Enter name of Grocery to add : ").lower()
	if new_Grocery in Grocery_list:
		print((new_Grocery) + " already exist in the list")

	if new_Grocery ==  'int':
		print("invalid input")

	else:
		Grocery_list.append(new_Grocery)
		print((new_Grocery) + " has been added to the list.")
	
def Remove_Grocery(remove_Grocery,Grocery_list = []):
	remove_Grocery = input("Enter name of Grocery to remove: ").lower()
	if remove_Grocery in Grocery_list:
		Grocery_list.remove(remove_Grocery)
		print((remove_Grocery) + " has been removed from the list. ")
		
	else:
		print((remove_Grocery) + " is not in the list. ")


def show_all_available_items(Grocery_list = []):

		print(Grocery_list)




	

