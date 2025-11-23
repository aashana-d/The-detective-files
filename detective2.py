def read_file(case_filename):
    with open (case_filename,'r') as file:
        lines = file.read().strip().split('\n')
    return lines

def get_info(case_list):
    options = ["Case Number", "Incident Type", "Lead Officer", "Suspect Description"]
    print("1. Case Number")
    print("2. Incident Type")
    print("3. Lead Officer")
    print("4. Suspect Description")
    number = int(input('\nEnter the sno. of the detail: '))
    while not (1<= number <=4):
        number = int(input('Invalid input. Try again: '))
        
    if 1<= number and number <=4:
        details_req = f"\nHere is the detail you requested about the case:\n# {options[number - 1]}: {case_list[number - 1]}"
        print (details_req)
    return  details_req  

def get_suspects(case_filename): 
    
    for ch in case_filename:
        if ch.isdigit():
            case_number = ch
    unified_list = [] 
    serial_no_suspect = 1
    while serial_no_suspect <=3:
        filename_suspect = (f"{case_number}suspect{serial_no_suspect}.txt")
        data_of_suspect = read_file(filename_suspect)
        unified_list.extend(data_of_suspect)
        serial_no_suspect = serial_no_suspect + 1
    return unified_list

def display_suspects(unified_list):
    suspect_number = 1
    suspect_data = unified_list.copy()
    while suspect_data:
        name_suspect = suspect_data.pop(0)
        suspect_description = suspect_data.pop(0)

        print(f'# Suspect {suspect_number}')
        print(f'{name_suspect}')
        print(f'{suspect_description}\n')
        suspect_number = suspect_number +1   

def main():
    message = '<< Welcome to Sherlock Desk >>'
    print((len(message)*'*'))
    print (message)
    print((len(message)*'*'))
    accepted_input = 'y'
    while accepted_input =='y' or accepted_input =='Y': 
        case_filename = input('Enter casefile name: ')
        case_list = read_file(case_filename)
        get_info(case_list)
        
        possible_suspects = input ('\nSee possible suspects?: ')
        unified_list = get_suspects(case_filename)
        display_suspects(unified_list)
        accepted_input = input("\nInvestigate more?: ")  
    print("<< Session Terminated >>") 
    
main()