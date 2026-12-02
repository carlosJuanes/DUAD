from clases import Users, Session, Cars, Addresses



print("1- Get all cars that do not have an associated user")
cars=Cars()
carlos=cars.get_cars_without_user()
print(f"\n")

print("2- Get all users who have more than one associated automobile")
cars=Cars()
cars.get_user_with_multiple_cars()
print(f"\n")

print("3- Get all addresses that contain the word 'street' in their name.")
add=Addresses()
add.get_address_with_street_word()
print(f"\n")

print("4- Create a function that prints all the cars and addresses of a user, given their ID.")
user=Users()
user.show_users_data(5)
print(f"\n")