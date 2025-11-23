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
        accepted_input = input("\nInvestigate more?: ")  
    print("<< Session Terminated >>")        
        
main()