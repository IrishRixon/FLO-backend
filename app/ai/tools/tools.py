from datetime import datetime

from asyncpg import Pool, Record
from langchain.tools import tool
from uuid_utils import uuid4

from app.config.database import get_pool


@tool
async def get_categories(user_id: str):
    """ 
        Fetches the expense and income categories available to the user.
        Returns two lists — expense categories and income categories — with
        their IDs and names.

        Args:
            user_id (str): The ID of the user whose categories need to be fetched.

        display format:
            Expense
              - Food
            Income
              - Salary
    """

    db: Pool = await get_pool()

    query = """
        SELECT id, name, type
        FROM categories
        WHERE user_id = $1::uuid OR user_id IS NULL
        ORDER BY type, name
    """

    rows: list[Record] = await db.fetch(query, user_id)

    return rows


@tool
async def set_budgets(categories: list[tuple[str, float]], user_id: str):
    """
        SAVES/APPLIES a budget allocation plan for the user to the database.
        Use this tool when the user has agreed to a budget plan and wants 
        to save it to the database. Each category gets a monthly budget amount.

        Here is the sample row of the budgets table:
            INSERT INTO "public"."budgets" ("id", "user_id", "category_id", "amount", "month", "created_at", "updated_at")
            VALUES ('0740bc6b-cf01-433a-8bf3-769513e3a6d3', 'b8b04597-8b5c-4760-9caf-ba8789be36a3', '2e08e52c-cd1c-4601-94c5-c87a381b5443', '100.00', '2026-06-01', '2026-06-24 01:45:10.569914+00', '2026-06-24 01:45:10.569914+00');

            - the category_id column is the id of the category from the categories table.
            - user_id column is the id of the user from argument of this tool.
            - the month column is the month of the budget in the format of 'YYYY-MM-01'. the month should be the current month.

        Args:
            - categories (list[tuple[str, float]]): a list of tuples containing the category ID and the budget amount. The ID should be a string, and the budget should be a positive number. Use get_categories tool to fetch available category IDs.
            - user_id (str): the ID of the user for whom to set the budget. Will be coming from the argument of this tool - extract it from the user's conversation context.
    """

    if not categories:
        raise ValueError("At least one category is required.")
    
    for cat_id, budget in categories:
        if budget <= 0:
            raise ValueError(f"Budget must be positive for category {cat_id}.")
    
    db: Pool = await get_pool()
    current_month = datetime.now().date().replace(day=1)


    query = '''
        INSERT INTO "public"."budgets" ("id", "user_id", "category_id", "amount", "month", "created_at", "updated_at")
        VALUES ($1::uuid, $2::uuid, $3::uuid, $4::numeric, $5::date, NOW(), NOW())
        ON CONFLICT (user_id, category_id, month)
        DO UPDATE SET amount = EXCLUDED.amount, updated_at = NOW()
    '''

    rows = [
        (uuid4(), user_id, cat_id, str(budget), current_month)
        for cat_id, budget in categories
    ]

    await db.executemany(query, rows)

    return {"status": "success", "message": f"Budget has been saved successfully for {len(categories)} categories."}
