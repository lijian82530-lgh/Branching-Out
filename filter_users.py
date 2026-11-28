import json #是能处理 json 文件的 模块


def filter_users_by_name(name):
    with open("users.json", "r") as file: #with open 文件也会自动关闭 after using
        users = json.load(file)

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]   #直接装进新列表，，而学过的filtered_users = []/for user in users:/if user["name"].lower() == name.lower():/ filtered_users.append(user)
    #user.get("name", "")

    for user in filtered_users:
        print(user)

def filter_users_by_age(age):
    file = open("users.json", "r") # with open () as file
    users = json.load(file)
    filtered_users = []
    for user in users:
        if user["age"].lower() == age.lower()
            filtered_users.append(user)
    for user in filtered_users:
        print(user)
    file.close()

def filter_users_by_email(email):
  with open("users.json", "r") as file:
      users = json.load(file)

  filtered_users = [user for user in users if user.get("email", "").lower() == email.lower()]

  for user in filtered_users:
      print(user)


if __name__ == "__main__":
    filter_option = input("What would you like to filter by? (Currently, only 'name' is supported): ").strip().lower() #全掉前后空格， 不区分大小写

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)
    else:
        print("Filtering by that option is not yet supported.")
