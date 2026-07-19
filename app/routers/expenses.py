from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Expense, User
from app.schemas import ExpenseCreate, ExpenseResponse
from app.auth import get_current_user
from fastapi import HTTPException
from sqlalchemy import func, asc
from datetime import date
from typing import Optional
from fastapi import Query


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post("/", response_model=ExpenseResponse)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_expense = Expense(
    title=expense.title,
    amount=expense.amount,
    category=expense.category,
    date=expense.date,
    owner_id = current_user.id
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

@router.get("/", response_model=list[ExpenseResponse])

def get_expenses(
    category: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    skip: int = Query(0, ge=0),
    sort_by: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Expense).filter(
        Expense.owner_id == current_user.id
    )

    if category:
        query = query.filter(
            Expense.category == category
        )
    if search:
        query = query.filter(
            Expense.title.ilike(f"%{search}%")
    )

    if start_date:
        query = query.filter(
            Expense.date >= start_date
        )

    if end_date:
        query = query.filter(
            Expense.date <= end_date
        )
    if sort_by == "amount":
        query = query.order_by(asc(Expense.amount))

    elif sort_by == "date":
        query = query.order_by(asc(Expense.date))

    elif sort_by == "title":
        query = query.order_by(asc(Expense.title))
    return query.offset(skip).limit(limit).all()

    

@router.get("/summary", response_model=dict)
def expense_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    total = db.query(
        func.sum(Expense.amount)
    ).filter(
        Expense.owner_id == current_user.id
    ).scalar()

    count = db.query(
        Expense
    ).filter(
        Expense.owner_id == current_user.id
    ).count()

    return {
        "total_expense": total or 0,
        "number_of_expenses": count
    }

@router.put("/{expense_id}", response_model=ExpenseResponse)
def update_expense(
    expense_id: int,
    updated_expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    expense = db.query(Expense).filter(
    Expense.id == expense_id,
    Expense.owner_id == current_user.id
    ).first()

    if not expense:
        raise HTTPException(
           status_code=404,
           detail="Expense not found"
       )

    expense.title = updated_expense.title
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category
    expense.date = updated_expense.date

    db.commit()
    db.refresh(expense)

    return expense

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    expense = db.query(Expense).filter(
    Expense.id == expense_id,
    Expense.owner_id == current_user.id
    ).first()

    if not expense:
        return {"message": "Expense not found"}

    db.delete(expense)
    db.commit()

    return {"message": "Expense deleted successfully"}