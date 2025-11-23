"""
The terminal flickers on. A new case drops into your lap: one file, four clues, and a growing list of suspects. It’s up to you to sift through the facts, ask the right questions, and narrow the field. Every command you run pulls another thread in the investigation.You'll build your own investigative toolkit, some small, focused functions that help you read case files, pull up details on demand, and scan through suspects with precision. Each step brings you closer to the truth, powered by logic, input, and a little bit of string slicing magic. The truth is out there, and hidden in the lines

The accepted case files are attached with the folder.

"""
def read_file(case_filename): 
    with open(case_filename, 'r') as file:
        lines = file.read().strip().split('\n')
    return lines

def get_info(case_list):
    options = ["Case Number", "Incident Type", "Lead Officer", "Suspect Description"]
    print("1. Case Number")
    print("2. Incident Type")
    print("3. Lead Officer")
    print("4. Suspect Description")

    number = int(input('\nEnter the sno. of the detail: '))
    while not (1 <= number <= 4):
        number = int(input('Invalid input. Try again: '))
        
    details_req = f"\nHere is the detail you requested about the case:\n# {options[number - 1]}: {case_list[number - 1]}"
    print(details_req)
    return details_req

def get_suspects(case_filename): 
    for digits in case_filename:
        if digits.isdigit():
            case_number = digits

    unified_list = []
    serial_no_suspect = 1
    while serial_no_suspect <= 3:
        filename_suspect = f"{case_number}suspect{serial_no_suspect}.txt"
        data_of_suspect = read_file(filename_suspect)
        unified_list.extend(data_of_suspect)
        serial_no_suspect += 1
    return unified_list

def display_suspects(unified_list):
    suspect_number = 1
    suspect_data = unified_list.copy()
    while suspect_data:
        name_suspect = suspect_data.pop(0)
        suspect_description = suspect_data.pop(0)

        print(f'\n# Suspect {suspect_number}')
        print(f'{name_suspect}')
        print(f'{suspect_description}\n')
        suspect_number += 1

def match_suspects(case_list, unified_list):
    for i in range(0, len(unified_list), 2):
        suspect_name = unified_list[i]
        suspect_description = unified_list[i+1]
        if suspect_description == case_list[3]:
            return f'\n--Suspect named {suspect_name} is a match!--'
    return 'No match found in suspects'

def main():
    message = '<< Welcome to Sherlock Desk >>'
    print(len(message) * '*')
    print(message)
    print(len(message) * '*')

    accepted_input = 'y'
    while accepted_input.lower() == 'y':
        case_filename = input('Enter casefile name: ')
        case_list = read_file(case_filename)
        get_info(case_list)

        possible_suspects = input('\nSee possible suspects?: ')
        unified_list = get_suspects(case_filename)
        display_suspects(unified_list)

        if possible_suspects.lower() == 'y':
            input('Check for a match? ')
            print(match_suspects(case_list, unified_list))
            
        accepted_input = input("\nInvestigate more?: ")

    print("<< Session Terminated >>") 
    
main()
