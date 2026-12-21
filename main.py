from display import menu_display, sort_display, filter_display, analytics_display, search_expense_display, update_column_display
from analytics import Analytics
from expense_tracker import ExpenseTracker
from datetime import datetime
expense_tracker = ExpenseTracker()
analytics = Analytics()
while True:
    ask_expense_id = "Enter expense id -> "
    ask_number = "Enter the number here -> "
    print(menu_display())
    try:
        choice = int(input("| Enter number here -> "))
    except ValueError:
        print("Enter a whole number.")
    else:
        if choice == 1:
            description = input("Enter a desription -> ")
            amount = input("Enter an amount -> ")
            category = input("Enter a category -> ")
            print("Date of expense:")
            year = input("Enter year -> ")
            month = input("Enter month -> ")
            day = input("Enter day -> ")

            print(expense_tracker.add_expense(description, amount, category, year, month, day))

        elif choice == 2:
            expenses = expense_tracker.view_expense()

            if len(expenses) == 0:
                print("No information available.")
            else:
                for i in range(len(expenses)):
                    view_expense_id = expenses[i][0]
                    view_description = expenses[i][1]
                    view_amount = expenses[i][2]
                    view_category = expenses[i][3]
                    view_date = expenses[i][4]
                    print(f"| ID: {view_expense_id} | Description: {view_description} | Amount: {view_amount} | Category: {view_category} | Date: {view_date}")

        elif choice == 3:
            print(search_expense_display())
            search_expense_choice = input("Enter your choice -> ")
            try:
                search_expense_choice = int(search_expense_choice)
            except ValueError:
                print("Choice must be a whole number.")
            else:
                if (search_expense_choice <= 0) or (search_expense_choice > 3):
                    print("Invalid choice.")
                else:
                    if search_expense_choice == 1:
                        try:
                            search_expense_id = int(input(ask_expense_id))
                        except ValueError:
                            print("Expense id must be a whole number.")
                        else:
                            if search_expense_id <= 0:
                                print("Expense id must be a positive whole number.")
                            else:
                                expense_answer = expense_tracker.search_expense(expense_id=search_expense_id)
                                if len(expense_answer) == 0:
                                    print("Invalid information")
                                for i in range(len(expense_answer)):
                                    expense_answer_id = expense_answer[i][0]
                                    expense_answer_description = expense_answer[i][1]
                                    expense_answer_amount = expense_answer[i][2]
                                    expense_answer_category = expense_answer[i][3]
                                    expense_answer_date = expense_answer[i][4]
                                    print(f"| ID: {expense_answer_id} | Description: {expense_answer_description} | Amount: {expense_answer_amount} | Category: {expense_answer_category} | Date: {expense_answer_date}")
                    else:
                        if search_expense_choice == 2:
                            search_expense_description = input("Enter expense description -> ")
                            expense_answer = expense_tracker.search_expense(description=search_expense_description)
                            
                        elif search_expense_choice == 3:
                            search_expense_category = input("Enter expense category -> ")
                            expense_answer = expense_tracker.search_expense(category=search_expense_category)

                        if len(expense_answer) == 0:
                            print("Invalid information")
                        else:
                            for i in range(len(expense_answer)):
                                expense_answer_id = expense_answer[i][0]
                                expense_answer_description = expense_answer[i][1]
                                expense_answer_amount = expense_answer[i][2]
                                expense_answer_category = expense_answer[i][3]
                                expense_answer_date = expense_answer[i][4]
                                print(f"| ID: {expense_answer_id} | Description: {expense_answer_description} | Amount: {expense_answer_amount} | Category: {expense_answer_category} | Date: {expense_answer_date}")

        elif choice == 4:
            print(update_column_display())
            try:
                update_choice = int(input(ask_number))
            except ValueError:
                print("Choice must be a whole number.")
            else:
                if (update_choice <= 0) or (update_choice > 4):
                    print("Invalid choice")
                else:
                    try:
                        update_expense_id = int(input(ask_expense_id))
                    except ValueError:
                        print("Expense id must be a whole number.")
                    else:
                        if update_expense_id <= 0:
                            print("Expense id must be a positive whole number.")
                        else:
                            if update_choice == 4:
                                try:
                                    update_year = int(input("Enter year -> "))
                                except ValueError:
                                    print("Year must be a whole number.")
                                else:
                                    try:
                                        update_month =  int(input("Enter month -> "))
                                    except ValueError:
                                        print("Month must be a whole number")
                                    else:
                                        try:
                                            update_day = int(input("Enter day -> "))
                                        except ValueError:
                                            print("Day must be a whole number.")
                                        else:
                                            try:
                                                update_date = datetime(update_year, update_month, update_day)
                                            except ValueError:
                                                print("Invalid date")
                                            else:
                                                expense_update = expense_tracker.update_expense(update_expense_id, update_choice, date=update_date)
                            else:
                                update_value = input("Enter value -> ")
                                expense_update = expense_tracker.update_expense(update_expense_id, update_choice, update_value)
                            print(expense_update)

        elif choice == 5:
            try:
                delete_expense_id = int(input(ask_expense_id))
            except ValueError:
                print("Expense id must be a whole number")
            else:
                if delete_expense_id <= 0 :
                    print("Expense id must be a positive whole number.")
                else:
                    expense_delete = expense_tracker.delete_expense(delete_expense_id)
                    print(expense_delete)

        elif choice == 6:
            print(filter_display())
            try:
                filter_choice = int(input(ask_number))
            except ValueError:
                print("Choice must be a whole number")
            else:
                if (filter_choice < 0) or (filter_choice > 3):
                    print("Invalid choice")
                else:
                    if filter_choice == 1:
                        category_value = input("Enter value -> ")
                        expenses_data = expense_tracker.filter_expenses(filter_choice, category_value)

                    elif filter_choice == 2:
                        try:
                            year = int(input("Enter year -> "))
                        except ValueError:
                            print("Year must be a whole number.")
                        try:
                            month = int(input("Enter month -> "))
                        except ValueError:
                            print("Month must be a whole number.")
                        else:
                            if month <= 0 or month > 12:
                                print("Invalid month.")      
                        try:
                            day = int(input("Enter day -> "))
                        except ValueError:
                            print("Day must be a whole number.")
                        else:
                            if day <= 0 or day < 31:
                                print("Invalid day")
                        try:
                            date = datetime(year, month, day)
                        except ValueError:
                            print("Invalid date")
                        else:
                            if (date.year > datetime.today().year) or  (date.year < ((datetime.today().year) -  100)):
                                print("Invalid date")
                        expenses_data = expense_tracker.filter_expenses(filter_choice, date=date)

                    elif filter_choice == 3:
                        amount_value = input("Enter value -> ")
                        expenses_data = expense_tracker.filter_expenses(filter_choice, value=amount_value)
                    else:
                        print("Invalid choice")
                    if (len(expenses_data) == 0) or (expenses_data == None):
                        "No such information."
                    else:
                        for i in range(len(expenses_data)):
                            filter_expense_id = expenses_data[i][0]
                            filter_expense_description = expenses_data[i][1]
                            filter_expense_amount = expenses_data[i][2]
                            filter_expense_category = expenses_data[i][3]
                            filter_expense_datetime = expenses_data[i][4]
                            print(f"| ID: {filter_expense_id} | Description: {filter_expense_description} | Amount: {filter_expense_amount} | Category: {filter_expense_category} | Date: {filter_expense_datetime}")

        elif choice == 7:
            print(sort_display())
            try:
                sort_choice = int(input("Enter your choice -> "))
            except ValueError:
                print("Choice must be a whole number")
            else:
                if (sort_choice <= 0) or (sort_choice > 8):
                    print("Invalid choice")
                else:
                    sort_expense_data = expense_tracker.sort_expenses(sort_choice)
                    for i in range(len(sort_expense_data)):
                        sort_expense_data_id = sort_expense_data[i][0]
                        sort_expense_data_description = sort_expense_data[i][1]
                        sort_expense_data_amount = sort_expense_data[i][2]
                        sort_expense_data_category = sort_expense_data[i][3]
                        sort_expense_data_datetime = sort_expense_data[i][4]
                        print(f"| ID: {sort_expense_data_id} | Description: {sort_expense_data_description} | Amount: {sort_expense_data_amount} | Category: {sort_expense_data_category} | Date: {sort_expense_data_datetime}")

        elif choice == 8:
            analytics.convert_to_panda(expense_tracker.system_connection)
            analytics.export_to_csv()
            print("Done! Check for file named expense_tracker.csv")

        elif choice == 9:
            analytics.convert_to_panda(expense_tracker.system_connection)
            print(analytics_display())
            try:
                analytics_choice = int(input("Enter your choice -> "))
            except ValueError:
                print("Choice must be a whole number.")
            else:
                if (analytics_choice <= 0) or (analytics_choice > 4):
                    print("Invalid choice")
                else:
                    if analytics_choice == 1:
                        print(analytics.spending_by_category())

                    elif analytics_choice == 2:
                        print(analytics.analyze_exp())

                    elif analytics_choice == 3:
                        print(analytics.spending_patterns())

                    elif analytics_choice == 4:
                        print(analytics.spending_by_month())

        elif choice == 10:
            analytics.convert_to_panda(expense_tracker.system_connection)
            data_to_display = analytics.get_chart()
            print("Chart has been viewed.")

        elif choice == 11:
            print(expense_tracker.calculate_statistics())

        elif choice == 12:
            print("Have a great day!")
            break
        else:
            print("Invalid choice. Try again.")
            #https://stackoverflow.com/questions/3325467/sqlalchemy-equivalent-to-sql-like-statement