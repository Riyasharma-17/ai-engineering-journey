from pydantic import BaseModel, Field

class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    currency: str = Field(min_length=3,max_length=3)
    category: str = Field(min_length=1,max_length=50)
    note: str | None = Field(default=None, max_length=250)

class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    currency: str | None = Field(default=None,min_length=3, max_length=3)
    category: str | None = Field(default=None,min_length=1,max_length=50)
    note: str | None = Field(default=None,max_length=250)

class ExpenseOut(BaseModel): #what data your API sends back to the client (response)
    id:int
    amount:float
    currency:str
    category:str
    note: str | None = None
