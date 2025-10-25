import Grocery_App_Function

Grocery_list = []

prompt = """

	WELCOME TO NELLY GROCERY STORE APP
1-> Enter Menu

	"""

print(prompt)
new_Grocery = ""
remove_Grocery = ""

while True:
	choice = input("Press 1: ")

	match choice:
		case "1":
			menu = """
			1-> Add item
			2-> Remove item
			3-> Show all available items
			0-> Exit
			"""
			print(menu)
			
			choice = input("Enter choice: ")
				
			match choice:

				case "1":

					Grocery_App_Function.Add_Grocery(new_Grocery,Grocery_list)
					
				case "2":
		
					Grocery_App_Function.Remove_Grocery(remove_Grocery,Grocery_list)


				case "3":
		
					Grocery_App_Function.show_all_available_items(Grocery_list)
				






