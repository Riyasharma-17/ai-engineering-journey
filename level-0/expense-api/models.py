from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class ExpenseCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    amount: Decimal = Field(gt=0, allow_inf_nan=False, max_digits=12, decimal_places=2)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    category: str = Field(min_length=1, max_length=50)
    note: str | None = Field(default=None, max_length=250)


class ExpenseUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    amount: Decimal | None = Field(default=None, gt=0, allow_inf_nan=False, max_digits=12, decimal_places=2)
    currency: str | None = Field(default=None, pattern=r"^[A-Z]{3}$")
    category: str | None = Field(default=None, min_length=1, max_length=50)
    note: str | None = Field(default=None, max_length=250)

    @field_validator("amount", "currency", "category", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("cannot be null")
        return value


class ExpenseOut(BaseModel): #what data your API sends back to the client (response)
    id:int
    amount:float
    currency:str
    category:str
    note: str | None = None
