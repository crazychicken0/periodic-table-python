import urllib.request, pathlib, json, time

table_path = pathlib.Path("./PeriodicTable.json")

if not table_path.is_file():
    urllib.request.urlretrieve("https://github.com/Bowserinator/Periodic-Table-JSON/raw/refs/heads/master/periodic-table-lookup.json", "./PeriodicTable.json")


with open("PeriodicTable.json", "r", encoding='utf-8') as file:
    full_table = json.load(file)

index = []

def get_name(symbol):
    for element in full_table["order"]:
        if full_table[element]["symbol"].lower() == symbol.lower():
            return element
        
def get_name_config(configuration):
    for element in full_table["order"]:
        if full_table[element]["electron_configuration"] == configuration or full_table[element]["electron_configuration_semantic"] == configuration:
            return element

def print_data(name):
    element_data = full_table[name]

    melting_point = (f"{element_data['melt']} K") if not element_data['melt'] == None else ("Does not melt.")

    print(f"Name:               {name}")
    print(f"Symbol:             {element_data['symbol']}")
    print(f"Atomic Mass:        {element_data['atomic_mass']}")
    print(f"Melting Point:      "+ melting_point)
    print(f"Phase (room temp.): {element_data['phase']}")
    print(f"Atomic Number:      {element_data['number']}")
    print(f"Discovered By:      {element_data['discovered_by']}")
    print(f"Category:           {element_data['category']}")
    print(f"Electron Config:    {element_data['electron_configuration']}")
    print(f"Noble Gas Config:   {element_data['electron_configuration_semantic']}")

    print("\n\n\n")

if __name__ == "__main__":
    print("Welcome to PeriodicHelper version 1.2. ('quit' to exit or 'all' to print all elements)")
    usr_input = input("\nGet data from [S]ymbol, [N]ame, or [E]lectron configuration? ")
    while True:

        if usr_input.lower() == "s":
            name = get_name(input("\nEnter Symbol: "))
        elif usr_input.lower() == "n":
            name = input('\nEnter Name: ')
        elif usr_input.lower() == "e":
            name = get_name_config(input("Enter electron config: "))
        elif usr_input.lower() == "quit":
            print("Thanks for using PeriodicHelper!")
            break
        elif usr_input.lower() == "all":
            for element in full_table["order"]:
                print_data(element)
                time.sleep(1)
        else:
            print("Error: incorrect input")
            break
        try:
            print(f"Data for element {name.upper()}:\n")
            print_data(name)
        except:
            print("Element not found.")