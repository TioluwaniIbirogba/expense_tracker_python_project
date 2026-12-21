def menu_display():
    return " _______________________\n|    Expense Tracker    |\n|_______________________|\n| 1- Add expense        |\n| 2- View expenses      |\n| 3- Search expense     |\n| 4- Update expense     |\n| 5- Delete expense     |\n| 6- Filter expenses    |\n| 7- Sort expenses      |\n| 8- Export data to CSV |\n| 9- Expenses analytics |\n| 10- Visualize chart   |\n| 11- View statistics   |\n| 12- Leave program     |"

def search_expense_display():
    return " ___________________\n|Search expense by: |\n|1- Expense id      |\n|2- Description     |\n|3- Category        |\n|___________________|"

def update_column_display():
    return " ______________\n|Update:       |\n|1- Description|\n|2- Amount     |\n|3-  Category  |\n|4- Date       |\n|______________|"

def sort_display():
    return " __________________________\n|Sort expenses by:         |\n|1- Amount increasing      |\n|2- Amount decreasing      |\n|3- Description A -> Z     |\n|4- Description Z -> A     |\n|5- Date furthest -> recent|\n|6- Date recent -> furthest|\n|7- Category A -> Z        |\n|8- Category Z -> A        |\n|__________________________|"

def filter_display():
    return "______________________\n|Filter expenses by: |\n|1- Category         |\n|2- Date             |\n|3- Amount           |\n|____________________|"

def analytics_display():
    return " _____________________________\n|     Panda data analysis     |\n|_____________________________|\n|1- Total expenses by category|\n|2- Top 5 spending by category|\n|3- Spending patterns         |\n|4- Expenses by month         |\n|_____________________________|"