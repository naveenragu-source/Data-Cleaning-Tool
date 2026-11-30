#cleaning name data
def clean_name(name):
    '''Clean name by lower,strip,special characters,title,'''
    clean=name.lower()
    clean=name.strip()
    for ch in ["-","_",":",";",",","."]:
        if ch in clean:
            clean=clean.replace(ch," ")
    while "  "in clean:
        clean=clean.replace("  "," ")
    clean=clean.strip().title()
    check=clean.replace(" ","")
    if check.isalpha():
        return clean
    else:
        return "Invalid Name"

#cleaning e-mail
def clean_email(email):
    '''clean email by lower,strip and validates the address'''
    cleaned = email.lower().strip()
    
    #checking @ and . are present in the email
    if "@" not in cleaned or "." not in cleaned:
        return "Invalid Email"
    
    #splits the email into two parts to verify
    parts = cleaned.split("@")
    if len(parts) != 2:
        return "Invalid Email"
    
    username, domain = parts
    
    # Username must not be empty
    if len(username) == 0:
        return "Invalid Email"
    
    # Domain must not have another @ and must have dots
    if "@" in domain or "." not in domain:
        return "Invalid Email"
    
    # Check domain parts
    for part in domain.split("."):
        if len(part) == 0:
            return "Invalid Email"
    
    return cleaned

#cleaning phone
def clean_phone(phone):
    '''cleans phone number by strip,length,validates the format'''
    clean=phone.strip()
    cleaned=""
    #removing special characters only storing digits
    for ch in clean:
        if ch.isdigit():
            cleaned+=ch
    #validating the length of the number
    if len(cleaned)!=10:
        return "Invalid Number"

    return f"({cleaned[:3]}) {cleaned[3:6]}-{cleaned[6:]}"

#processing records
def process_record(record):
    '''process records name,email,phone'''
    if not record:
        return f"No records to process"
    #process name,email,phone
    name=clean_name(record[0])
    email=clean_email(record[1])
    phone=clean_phone(record[2])

    #validity checking
    is_valid=(name!="Invalid Name" and email!="Invalid Email" and phone!="Invalid Number")

    issues=[]
    if name=="Invalid Name":
        issues.append("Invalid Name")
    if email=="Invalid Email":
        issues.append("Invalid Email")
    if phone=="Invalid Number":
        issues.append("Invalid Numbmer")

    #returning the record
    return {
        "name":name,
        "email":email,
        "phone":phone,
        "valid":is_valid,
        "issues":issues
    }
#input getting
def get_input():
    '''Getting input from user'''
    raw_records=[]
    print("Enter the data's according to the instruction")
    print("Enter the data (name,email,phone) in a comma separated")
    print("if the record entry is done. just type done.")
    while True:
        record=input("-> ").strip().split(",")
        if record[0].lower()=="done":
            print("Data entry is finished")
            break
        if len(record)!=3:
            print("Not enough record details. missed something...")
            continue
        raw_records.append(record)
    return raw_records

#display the records
def display_records(cleaned_records):
    '''Display the cleaned records'''
    if not cleaned_records:
        print("No records to display.")
        return
    print("=" * 40)
    print("CLEANED RECORDS".center(40))
    print("=" * 40)
    print()
    
    for index, record in enumerate(cleaned_records, 1):
        status = "✅ Valid" if record["valid"] else "⚠️ Issues found"
        
        print(f"Record {index}:")
        print(f"  Name:   {record['name']}")
        print(f"  Email:  {record['email']}")
        print(f"  Phone:  {record['phone']}")
        print(f"  Status: {status}")
        
        if record["issues"]:
            print(f"  Issues: {', '.join(record['issues'])}")
        
        print()
        
# display the summary
def record_summary(cleaned_records):
    '''Summary of the records cleaned'''
    if not cleaned_records:
        print("No records to summarize.")
        return
    
    # Count totals
    total_records = len(cleaned_records)
    valid_records = sum(1 for r in cleaned_records if r["valid"])
    records_with_issues = total_records - valid_records
    
    # Count issues (extensible)
    issue_counts = {}
    for record in cleaned_records:
        for issue in record.get("issues", []):
            issue_counts[issue] = issue_counts.get(issue, 0) + 1
    
    # Display
    print("=" * 40)
    print("SUMMARY REPORT".center(40))
    print("=" * 40)
    print()
    print(f"  Total Records:        {total_records}")
    print(f"  Valid Records:        {valid_records}")
    print(f"  Records with Issues:  {records_with_issues}")
    print()
    
    if issue_counts:
        print("  Issues Found:")
        for issue, count in issue_counts.items():
            print(f"    - {issue}: {count}")
    else:
        print("  Issues Found: None")


#display_menu()
#show the data cleaning tool, 1.input,2.process,3.display,4.summary
def display_menu():
    '''menu options(1-5)'''
    print("="*30)
    print("DATA CLEANING TOOL".center(30))
    print("="*30)
    print(f"1.Enter data manually \n2.Process the records \n3.Display the records \n4.Summary of records \n5.Exit")
    print()

#Main function
def main():
    '''main menu for data cleaning'''
    raw_records=[]
    cleaned_records=[]
    display_menu()
    while True:
        print()
        print("1-5:(add,process,display,summary,exit)")
        choice=input("Enter the choice (1-5): ").strip()
        if choice=="1":
            print()
            raw_records=get_input()
        elif choice=="2":
            print()
            if not raw_records:
                print("NO records to process")
            else:
                print("PROCESSING STAGE")
                print("processing records...")
                for i,record in enumerate(raw_records,1):
                    print(f"{i}...")
                    clean=process_record(record)
                    cleaned_records.append(clean)
                print("Records processed")
                raw_records.clear()
        elif choice=="3":
            print()
            display_records(cleaned_records)
        elif choice=="4":
            print()
            record_summary(cleaned_records)
        elif choice=="5":
            print("Program has ended")
            break
        else:
            print("Invalid Choice❌")
if __name__=="__main__":
    main()

#revising the functions created so far
#clean_name,clean_email,clean_phone,process_records,get_input,display_records
#learned concepts:Falsy concept,function call function,input getting format,docstring,importing file using __name__="__main__"
#two things
#needs to show the raw records
#display only the records with issues.
