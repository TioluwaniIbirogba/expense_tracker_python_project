from datetime import datetime
import sqlite3

class ExpenseTracker:
    """Represents expense tracker object"""

    def __init__(self):
        """Constructs the expense tracker
        
        Args:
            conn(Connection): Connection to database
            c(Cursor): Cursor of connection
        """
        self.__conn = sqlite3.connect('expense.db')
        self.__c = self.__conn.cursor()
        self.__c.execute("""CREATE TABLE IF NOT EXISTS expenses(
                            Id INTEGER PRIMARY KEY AUTOINCREMENT,
                            Description TEXT NOT NULL,
                            Amount REAL NOT NULL,
                            Category TEXT,
                            Date DATETIME)""")

    @property
    def system_connection(self):
        "Returns connection cursor"
        return self.__c

    def add_expense(self, description:str, amount:int|float, category:str, year:int, month:int, day:int) -> str:
        """Adds an expense informations to the database.
        
        This function takes the informations of an expense, adds them to the database and returns how the process went.
        
        Args:
            description(str): Description of the expense
            amount(int|float): Amount of the expense
            category(str): Category of the expense
            year(int): Year of purchase of the expense
            month(int): Month of purchase of the expense
            day(int): Day of purchase of the expense
            
        Returns:
            str: How the process went.
        """
        if description.strip() == "":
            return "Description must not be empty."
        if category.strip() == "":
            return "Category must not be empty."
        try:
            amount = float(amount)
        except ValueError:
            return "Amount must be a number."
        else:
            if amount <= 0:
                return "Amount must be a positive number."
        try:
            year = int(year)
        except ValueError:
            return "Year must be a whole number."
        try:
            month = int(month)
        except ValueError:
            return "Month must be a whole number."
        else:
            if month <= 0:
                return "Month must be a positive number."
        try:
            day = int(day)
        except ValueError:
            return "Day must be a whole number."
        else:
            if (day <= 0) or (day > 31):
                return "Invalid day."
        try:
            date = datetime(year, month, day)
        except ValueError:
            return "Invalid date."
        else:
            if (date > datetime.today()) or (date.year < (datetime.today().year - 100)):
                return "Invalid date."
            
        with self.__conn:
            self.__c.execute("INSERT INTO expenses(Description, Amount, Category, Date) VALUES(:description, :amount, :category, :date)", {"description":description, "amount":amount, "category":category, "date":f"{date.year}-{date.month}-{date.day}"})

        return "Expense has been added to the tracker."

    def view_expense(self) -> list[list[str|int|float|datetime|None]]:
        """Returns the informations of all expenses in the database."""
        with self.__conn:
            self.__c.execute("""SELECT *  FROM expenses""")
            return self.__c.fetchall()

    def search_expense(self, expense_id:int=None, description:str=None, category:str=None) -> list[str|int|float|datetime|None]:
        """Searches for the information of a specific expense in the database.
        
        This function takes an information and returns all the informations of the expense that matches.
        
        Args:
            expense_id(int|None): ID of an expense
            description(str|None): Description of an expense
            category(str|None): Category of an expense
            
        Returns:
            list[int|str|float|datetime|None]: All informations of the expense
        """
        with self.__conn:
            if expense_id != None:
                self.__c.execute("SELECT * FROM expenses WHERE Id = :id", {"id":expense_id})
                return self.__c.fetchall()
            elif description != None:
                self.__c.execute("SELECT * FROM expenses WHERE Description = :description", {"description":description})
                return self.__c.fetchall()
            elif category != None:
                self.__c.execute("SELECT * FROM expenses WHERE Category = :category", {"category":category})
                return self.__c.fetchall()

    def update_expense(self, expense_id:int, column:int, value:str=None, date:datetime=None) -> str:
        """Updates an expense information in the database.
        
        The function takes the new information of the expense, replaces the old information with the new and returns the status of the process.
        
        Args:
            expense_id(int|None): ID of an expense
            column(int): Column of database
            value(str|None): New information of the expense to enter
            date(datetime): Date of purchase of the expense
            
        Returns:
            str: How the process of update went.
        """
        with self.__conn:
            
            try:
                column = int(column)
            except ValueError:
                return "Column choice must be a whole number."
            else:
                if (column <= 0) or (column > 4):
                    return "Column choice must be a positive whole number."
                else:
                    if column == 4:
                        if (date > datetime.today()) or (date.year < (datetime.today().year - 100)):
                            return "Unaccepted date."
                        else:
                            self.__c.execute("UPDATE expenses SET Date = :value WHERE Id = :id", {"value":f"{date.year}-{date.month}-{date.day}", "id":expense_id})
                            updated_rows = self.__c.rowcount
                            if updated_rows == 0:
                                return "Expense information was not updated. Back to main menu."
    
                            else:
                                return "Expense information was updated."
                    else:
                        if value.strip() == "":
                            return "Value can not be empty."
                        else:
                            if column == 1:
                                self.__c.execute("UPDATE expenses SET Description = :value WHERE Id = :id", {"value":value, "id":expense_id})
                            elif column == 2:
                                try:
                                    value = float(value)
                                except ValueError:
                                    return "Amount must be a number."
                                else:
                                    if value <= 0:
                                        raise ValueError("Amount must be a positive number.")
                                    else:
                                        self.__c.execute("UPDATE expenses SET Amount = :value WHERE Id = :id", {"value":value, "id":expense_id})
                            elif column == 3:
                                self.__c.execute("UPDATE expenses SET Category = :value WHERE Id = :id", {"value":value, "id":expense_id})
                        
                            updated_rows = self.__c.rowcount
                            if updated_rows == 0:
                                return "Expense information was not updated. Back to main menu."

                            else:
                                return "Expense information was updated."

    def delete_expense(self, expense_id:int) -> str:
        """Delete the informations of an expense in the database.
        
        This function tries to the expense and deletes its informations, if it exists, from the database.

        Args:
            expense_id(int): ID of the expense to be deleted

        Returns:
            str: How the process of deletion went
        """
        try:
            expense_id = int(expense_id)
        except ValueError:
            return "Expense id must be a whole number."
        else:
            if expense_id <= 0:
                return "Expense id must be a positive whole number."
        with self.__conn:
            self.__c.execute("DELETE FROM expenses WHERE Id = :id", {"id":expense_id})
            deleted_rows = self.__c.rowcount
            if deleted_rows == 0:
                return "Expense information was not deleted. Back to main menu."
            else:
                return "Expense information was deleted."
            

    def calculate_statistics(self) -> str:
        """Calculates or finds importants values of the expense in the database."""
        with self.__conn:
            self.__c.execute("SELECT SUM(Amount) FROM expenses")
            total_expense = self.__c.fetchall()
            self.__c.execute("SELECT AVG(Amount) FROM expenses")
            avg_expense = self.__c.fetchall()
            self.__c.execute("SELECT MAX(Amount) FROM expenses")
            highest_expense = self.__c.fetchall()
            self.__c.execute("SELECT MIN(Amount) FROM expenses")
            lowest_expense = self.__c.fetchall()
            self.__c.execute("SELECT COUNT(Id) FROM expenses")
            num_expense = self.__c.fetchall()
        return f"Total amount of expenses: {total_expense[0][0]}\nAmount average: {avg_expense[0][0]}\nHighest amount: {highest_expense[0][0]}\nLowest amount: {lowest_expense[0][0]}\nNumber of expenses: {num_expense[0][0]}"

    def filter_expenses(self, choice:int, value:str|int|float=None, date:datetime=None) -> str|list[list[int|float|str]|None]:
        """Filters the expenses in the database by category or date.
        
        This function takes an information and returns all expenses that has a matching information except an error occurs.
        
        Args:
            choice(int): Column of database
            value(str|int|float|None): Information used to filter expenses
            date(datetime): Date used to filter expenses
        
        Returns:
            str|list[list[int|float|str]|None]: Informations of expenses in the database filtered.
        """
        try:
            choice = int(choice)
        except ValueError:
            return "Choice must be a whole number."
        else:
            if (choice <= 0) or (choice > 3):
                "No valid choice was made."
        with self.__conn:
            if choice == 1:
                new_value = f"%{value}%"
                self.__c.execute("SELECT * FROM expenses WHERE Category LIKE :value", {"value":new_value})
                return self.__c.fetchall()
            elif choice == 2:  
                self.__c.execute("SELECT * FROM expenses WHERE Date = :date", {"date":f"{date.year}-{date.month}-{date.day}"})
                return self.__c.fetchall()
            elif choice == 3:
                try:
                    value = float(value)
                except ValueError:
                    return "Amount must be a number"
                else:
                    if value <= 0:
                        return "Amount must be a positive number."
                self.__c.execute("SELECT * FROM expenses WHERE Amount = :value", {'value':value})
                return self.__c.fetchall()

    def sort_expenses(self, choice:int) -> str|list[list[str|int|float]|None]:
        """Sorts expenses in given order."""
        with self.__conn:
            if choice == 1:
                self.__c.execute("SELECT * FROM expenses ORDER BY Amount ASC")
                return self.__c.fetchall()
            elif choice == 2:
                self.__c.execute("SELECT * FROM expenses ORDER BY Amount DESC")
                return self.__c.fetchall()
            elif choice == 3:
                self.__c.execute("SELECT * FROM expenses ORDER BY Description ASC")
                return self.__c.fetchall()
            elif choice == 4:
                self.__c.execute("SELECT * FROM expenses ORDER BY Description DESC")
                return self.__c.fetchall()
            elif choice == 5:
                self.__c.execute("SELECT * FROM expenses ORDER BY Date ASC")
                return self.__c.fetchall()
            elif choice == 6:
                self.__c.execute("SELECT * FROM expenses ORDER BY Date DESC")
                return self.__c.fetchall()
            elif choice == 7:
                self.__c.execute("SELECT * FROM expenses ORDER BY Category ASC")
                return self.__c.fetchall()
            elif choice == 8:
                self.__c.execute("SELECT * FROM expenses ORDER BY Category DESC")
                return self.__c.fetchall()
            else:
                return "Invalid Choice. Back to main menu."