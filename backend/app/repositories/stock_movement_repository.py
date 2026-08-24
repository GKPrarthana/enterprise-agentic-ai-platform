from sqlalchemy.orm import Session

from app.models.stock_movement import StockMovement


def create(
    db: Session,
    movement: StockMovement,
) -> StockMovement:
    db.add(movement)

    return movement


def get_all(
    db: Session,
) -> list[StockMovement]:
    return (
        db.query(StockMovement)
        .order_by(StockMovement.created_at.desc())
        .all()
    )


def get_by_id(
    db: Session,
    movement_id: int,
) -> StockMovement | None:
    return db.get(StockMovement, movement_id)