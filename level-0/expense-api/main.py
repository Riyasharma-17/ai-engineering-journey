from fastapi import FastAPI, HTTPException, Query, Response, status

from models import ExpenseCreate, ExpenseOut, ExpenseUpdate

app = FastAPI(title="Expense Tracker API")

expenses_db: dict[int, ExpenseOut] = {}
next_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/expenses", response_model=ExpenseOut, status_code=status.HTTP_201_CREATED)
def create_expense(payload: ExpenseCreate, response: Response) -> ExpenseOut:
    global next_id
    expense_id = next_id
    next_id += 1

    expense = ExpenseOut(id=expense_id, **payload.model_dump())
    expenses_db[expense_id] = expense
    response.headers["Location"] = f"/expenses/{expense_id}"
    return expense


@app.get("/expenses", response_model=list[ExpenseOut])
def list_expenses(
    category: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[ExpenseOut]:
    items = list(expenses_db.values())

    if category is not None:
        items = [item for item in items if item.category == category]

    return items[offset : offset + limit]


@app.get("/expenses/{expense_id}", response_model=ExpenseOut)
def get_expense(expense_id: int) -> ExpenseOut:
    expense = expenses_db.get(expense_id)
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    return expense


@app.patch("/expenses/{expense_id}", response_model=ExpenseOut)
def update_expense(expense_id: int, payload: ExpenseUpdate) -> ExpenseOut:
    existing = expenses_db.get(expense_id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")

    updates = payload.model_dump(exclude_unset=True)
    updated = existing.model_copy(update=updates)
    expenses_db[expense_id] = updated
    return updated


@app.put("/expenses/{expense_id}", response_model=ExpenseOut)
def replace_expense(expense_id: int, payload: ExpenseCreate) -> ExpenseOut:
    if expense_id not in expenses_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    expense = ExpenseOut(id=expense_id, **payload.model_dump())
    expenses_db[expense_id] = expense
    return expense


@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: int) -> None:
    if expense_id not in expenses_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    del expenses_db[expense_id]
