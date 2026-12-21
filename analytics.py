import os
import pandas as pd
import matplotlib.pyplot as plt

class Analytics:
    """Represents analytics object"""

    def __init__(self):
        """Constructs the analytics
        
        Args:
            df(None): Dataframe of expense tracker to analyse
            monthly_spending(Series): Amount of spending per month
            category_spending(Series): Amount of spending per category
        """
        self.__df = None
        self.__monthly_spending = None
        self.__category_spending = None

    def convert_to_panda(self, system_connection) -> None:
        """Convert database to dataframe
        
        This function takes all the informations in the database and puts it in a dataframe.
        
        Args:
            system_connection(Cursor): Cursor of database connection
        """
        data = system_connection.execute("""SELECT * FROM expenses""")
        self.__df = pd.DataFrame(data.fetchall())
        index_col = ["id", "description", "amount", "category", "date"]
        self.__df.columns = index_col

    def export_to_csv(self) -> None:
        """Exports dataframe information to a csv file."""
        self.__df.to_csv("expense_tracker.csv")

    def spending_by_category(self) -> str:
        """Calculates amount of money spent per category"""
        self.__category_spending = self.__df.groupby('category').amount.sum()
        return f"Spending by category:\n{self.__category_spending}"

    def analyze_exp(self) -> str:
        """Finds the top 5 most expensive categories spendings"""
        cat_max = self.__df.groupby('category').amount.sum()
        return f"Spending by category - Top 5:\n{cat_max.sort_index(ascending=False).head()}"

    def spending_patterns(self) -> str:
        """Finds the category with the most amount spent and the category with the most transactions used."""
        category_con = self.__df.groupby('category').amount.sum().max()
        category_tran = self.__df.groupby('category').amount.value_counts().max()
        return f"Category with the most spending:\n{category_con}\nCategory with the most transactions:\n{category_tran}"

    def spending_by_month(self) -> str:
        """Calculates money spent per month"""
        self.__df['month'] = pd.to_datetime(self.__df['date']).dt.month
        self.__monthly_spending = self.__df.groupby('month').amount.sum()
        return f"Monthly spending:\n{self.__monthly_spending}"

    def get_chart(self):
        """Displays two charts of the amount spent per category and per month."""
        self.__category_spending = self.__df.groupby('category').amount.sum()
        self.__df['month'] = pd.to_datetime(self.__df['date']).dt.month
        self.__monthly_spending = self.__df.groupby('month').amount.sum()

        plt.subplot(1, 2, 1)
        ax_1 = self.__category_spending.plot.bar()
        ax_1.set_title("Expenses by category")
        ax_1.set_xlabel("Category")
        ax_1.set_ylabel("Amount")
        
        plt.subplot(1, 2, 2)
        ax_2 = self.__monthly_spending.plot()
        ax_2.set_title("Monthly Expenses")
        ax_2.set_xlabel("Month")
        ax_2.set_ylabel("Amount")

        plt.tight_layout()
        return plt.show()